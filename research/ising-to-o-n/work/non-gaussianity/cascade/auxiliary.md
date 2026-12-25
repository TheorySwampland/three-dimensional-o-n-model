# 用一根独立白噪声隐藏一个振幅读数

**研究推导，待复核。** 在[确定小剂量的局部恢复](local.md)中，给原报告再加一根独立标量布朗运动，可以逐时去掉一个方向，保持加了标量噪声的目标均值不变。因而有固定正概率，几乎整个时段都须去掉一个范数趋于无穷的非负鞅所指的方向。以下证明这一必要条件和一份逐点辅助噪声的对照。尚未排除该鞅在很短的时间内集中。

## 有限维试验

令 $x$ 为有界实向量，先验有 FKG 格条件，取有界逐点递增的 $F=F(x)$，$\mathbb E F=0$。固定 $c>0$。$A$ 和 $W$ 是独立于 $x$ 的两份独立标准布朗运动，$A$ 是标量，$W$ 与 $x$ 维数相同。只在 $0\le s\le1$ 取观测，目标为
$$
                           T=c F+A_1.
$$
在当前历史下取协方差矩阵 $C_s=\operatorname{Cov}_s(x)$ 及列向量 $v_s=\operatorname{Cov}_s(F,x)$。以下选择可预测 $z_s$，令
$$
      K_s=(I+z_s z_s^{\mathsf T})^{-1}
          = I-\frac{z_s z_s^{\mathsf T}}{1+|z_s|^2},
           \qquad
      dD_s=K_s^{1/2}(x\,ds+dW_s-z_s\,dA_s).
$$
实际只给 $D$。再写
$$
 \begin{aligned}
       U_s&=\int_0^s K_r^{1/2}dD_r,&
       R_s&=\int_0^s K_r\,dr,\\
       b_s&=-\int_0^s z_r^{\mathsf T} K_r^{1/2}dD_r,&
       u_s&=\int_0^s K_r z_r\,dr,\qquad
       \Lambda_s=\int_0^s\frac{dr}{1+|z_r|^2}.
 \end{aligned}
$$
取反馈
$$
              z_s=c v_s+C_s u_s .
$$
那么
$$
 \boxed{\begin{aligned}
       d\pi_s(x)&\propto
          e^{U_s\cdot x-x^{\mathsf T}R_s x/2}\,d\pi_0(x),\\
       \operatorname{Law}(A_s\mid x,D_{[0,s]})
                      &=\mathcal N(b_s+u_s\cdot x,\Lambda_s),\\
       \widehat T_s&=0,\qquad
              z_s=\widehat{T x}_s\ge0,\qquad
              |u_s|^2\le s\Lambda_s .
 \end{aligned}}                                                       \tag{1}
$$
特别 $z$ 的每个分量都是非负鞅。

给出 $x$ 后，$dD_s-K_s^{1/2}x\,ds$ 的噪声协方差为单位阵，可用独立布朗运动表示。故 $x$ 的后验是所列指数式。固定图上以此式代入反馈，系数在有限参数上局部 Lipschitz，因为 $x,F$ 有界。$K$ 和 $K^{1/2}z$ 有界，$u$ 有界，故可构造全程。给定 $x$，在噪声的正交变换中补一根单位方向 $(z_s,1)/\sqrt{1+|z_s|^2}$，前面各行是 $K_s^{1/2}(I,-z_s)$。补上的布朗运动独立于前面变换后的布朗运动，且历史 $D$ 可只用前面的噪声和 $x$ 解出。把 $dA_s$ 按正交变换反解，便得第二行。

给定 $x$ 及历史，$T$ 的条件均值是 $cF+b_s+u_s\cdot x$，所以 $\operatorname{Cov}_s(T,x)=c v_s+C_s u_s$。用创新布朗运动 $dI_s=dD_s-K_s^{1/2}\widehat x_s ds$，$\widehat T_s=c\widehat F_s+b_s+u_s\cdot\widehat x_s$ 的扩散系数是
$$
          (c v_s+C_s u_s-z_s)^{\mathsf T} K_s^{1/2}=0 .
$$
漂移也为零，故均值不变。$u$ 的上界由 $|K_s z_s|^2\le(1+|z_s|^2)^{-1}$ 和 Cauchy 得到。

最后，若 $z\ge0$，则 $R$ 非对角元非正，故后验仍有格条件，$C,v$ 逐项非负，因而 $u,z$ 保持非负。可先在 $K$、观测及 $u$ 的方程中以 $z_+$ 代 $z$，此时可直接推出 $C,v,u\ge0$，故反馈的正部没有改变方程。这避免了首次到零时的符号问题。

## 从标量时钟恢复确定精度

设有一列上述问题，固定 $\|F\|_\infty\le1,\ \operatorname{Var}F\ge v_0>0$。假设对每个固定 $0<\delta<1$，在给出
$$
                         \sqrt\delta x+G
$$
后 $F$ 的平均条件方差趋零，$G$ 为独立标准正态向量。则
$$
       \boxed{\qquad
          \mathbb E[\mathbf1_{\{\Lambda_1\ge\delta\}}
                              \operatorname{Var}_1 F]\to0 .
              \qquad}                                              \tag{2}
$$

确实令 $a_s=(1+|z_s|^2)^{-1}$，$K_s\succeq a_s I$。在已知的 $dD_s$ 上乘 $\sqrt{a_s}K_s^{-1/2}$，另用独立白噪声补足单位瞬时协方差，得到漂移为 $\sqrt{a_s}x$ 的新向量报告。再乘 $\sqrt{a_s}$ 积分，漂移为 $a_s x$，协方差率为 $a_s I$。累计至 $\Lambda=\delta$ 停止。若时段不足，在证明其边缘分布时另从 $x$ 独立补足缺失的报告。给定 $x$，最终噪声为标准正态乘 $\sqrt\delta$，由确定的累计二次变差即可。除以 $\sqrt\delta$ 后无条件得到所需报告。事件 $\Lambda_1\ge\delta$ 上未使用额外的 $x$，所以将确定精度的预测器用于该事件，再用终局后验均值的最优性，即得 (2)。这里使用逐时的标量下界，未把随机矩阵 $R_1$ 的终值下界视为可逆的观测步骤。

## 鞅和后验协方差同时变大

取固定充分小的 $c>0$，只依赖 $v_0$。在 (2) 的条件下存在固定 $\eta>0$ 和终局可见事件 $E$，其概率至少为 $\eta$，使得
$$
 \boxed{\begin{aligned}
    &\Lambda_1\to0,\qquad |u_1|\to0,\qquad
                \operatorname{Var}_1 F\ge\eta,\qquad
                     u_1^{\mathsf T} C_1 u_1\ge\eta,\\
    &\int_0^1\mathbf1_{\{|z_s|\le M\}}\,ds\to0\quad(M<\infty),
                      \qquad \|C_1\|_{\rm op}\to\infty .
 \end{aligned}}                                                     \tag{3}
$$
各小量都可在 $E$ 上一致成立。

记 $H=\operatorname{Cov}_1(T,F)$。由 (1)，
$$
      H=c\operatorname{Var}_1 F+u_1^{\mathsf T}v_1\ge0,\qquad
      \mathbb E H=c\operatorname{Var}F\ge c v_0,\qquad
           \widehat A_{1}=-c\widehat F_1 .
$$
这里 $\widehat A_1$ 指终局对 $A_1$ 的均值。同时
$$
                 \operatorname{Var}_1 A_1=\Lambda_1+u_1^{\mathsf T}C_1 u_1.
$$
$T$ 的各固定阶矩一致有界。故 $\mathbb EH^2$ 一致有界，而且 $H$ 在 $\operatorname{Var}_1 F\le\eta_0$ 的部分至多贡献 $C\sqrt{\eta_0}$ 到期望。按 (2) 可取确定 $\delta_R\downarrow0$ 充分慢，使 $\Lambda_1\ge\delta_R$ 的部分对期望的贡献也趋零。

在 $D=\{\Lambda_1<\delta_R,\ u_1^{\mathsf T}C_1 u_1\le\eta_0\}$，有
$$
    \Pr(D)\le\Pr\{|A_1|\le 2c\}+(\delta_R+\eta_0)/c^2
                       \le C c+(\delta_R+\eta_0)/c^2 .
$$
因为 $|\widehat A_1|\le c$，并可对条件方差用 Chebyshev。不需 $A_1$ 在 $D$ 上仍为正态。同时 $H\le c+\sqrt{\eta_0}$。先取 $c$ 充分小，再取 $\eta_0$ 充分小，使上面三种例外对 $\mathbb E H$ 的总贡献少于 $c v_0/2$。余下事件由 Cauchy 有固定正概率下界。再减小 $\eta$ 并用 (1)，即得 (3)。

还有一份不依赖 $R$ 的恒等式，
$$
       \mathbb E[u_s\cdot z_s]=s-\mathbb E\Lambda_s .
$$
因为 $u_s=\int_0^s z_r/(1+|z_r|^2)\,dr$，把 $z_s$ 条件到每个 $r$ 时刻即可。特别，不能从 $u_1$ 的欧氏范数很小推出它与 $z_1$ 的内积很小。

## 三、四分量球面图的应用

采用[局部恢复的假设](local.md#结论)，即三维最近邻零场铁磁单位球面、偶周期磁化率端点 $\beta_*$、W、纯牛顿可积二荷纪录，先送热力学再送格距。$N=3,4$，取两块维数均不超过二的分色。记 $n=R^3,\ Y=nb_R^2$，在一固定盒的格点取
$$
       q_i=|s_i^A|^2-d/N,\qquad
                         x_i=\sqrt{\tau_R/Y}\,q_i .
$$
有限维律有格条件，可先在足够大的偶周期盒上实现。沿该页子列可选 $\tau_R\downarrow0$ 与有界逐坐标递增的 $F_R(q)$ 满足本页全部假设，且
$$
                \|C_0\|_{\rm op}\lesssim\tau_R,\qquad
                        |z_0|\lesssim c\sqrt{\tau_R}.
$$
确实前一式由[二点行和](gauss.md#两次报告)得到，后一式用任一单位方向与 $F_R$ 作协方差的 Cauchy。选一个有恢复的块和非零非负的内窗。若是第一块，用[两块的凸恢复](../arrival/rectify.md#高矩与格点应用)逼近其磁平方乘正系数；若是另一个块，用线性量减去凸恢复逼近该块磁平方乘负系数。两种选择均递增，先取 $\tanh$ 再定心除以二，保持严格正的极限方差。固定窗逼近及预测误差都可在同一列下趋零。将该页允许的一列小剂量换为其平方根作 $\tau_R$，则对任意固定 $\delta>0$，充分靠后时 $\delta\tau_R$ 仍不小于原剂量，由独立加噪即可得到 (2) 的输入。

因此 (3) 对这批振幅成立。爆炸的方向在下述意义下是稀疏的。写 $h_i=1/\sqrt{|B_R|}$，$B_R$ 为报告位置集合。因为 $z$ 非负，
$$
        \Pr\left\{\sup_{0\le s\le1} h\cdot z_s>\tau_R^{1/4}\right\}
                                     \lesssim c\tau_R^{1/4}
$$
由非负鞅最大不等式得到。因而可以在 (3) 的事件上再要求 $h\cdot z_s\le\tau_R^{1/4}$。例如在 $|z_s|\ge1$ 时，$z_{s,i}\le h_i$ 的位置对其平方范数贡献至多 $\tau_R^{1/4}$，其余位置的比例也至多 $\tau_R^{1/4}$。

## 每点另配一根独立噪声

取独立标量布朗运动 $A_i$，以 $T=cF+\sum_i h_i A_i(1)$ 为目标，仍用上一节等权单位列 $h$。分别读
$$
        dD_i=\sqrt{K_i}(x_i\,ds+dW_i-z_i\,dA_i/h_i),\qquad
            K_i=\frac1{1+(z_i/h_i)^2} .
$$
仍用 $z=c v+C u$，此时 $K$ 是以 $K_i$ 为对角元的对角阵，$u' = Kz$。与 (1) 同样的逐点反解给出 $\widehat T=0$，$z$ 仍是非负鞅，给定 $x$ 和历史后辅助量的方差在末时为 $\Lambda=\int_0^1\sum h_i^2 K_i\,ds$。而
$$
    0\le u_i'\le h_i/2,\qquad
    \mathbb E(1-\Lambda)
        =\mathbb E\int_0^1\sum_i K_i z_i^2\,ds
              \le h\cdot z_0 \lesssim c\sqrt{\tau_R}.
$$
因而
$$
      c^2\operatorname{Var}\widehat F_1
          =1-\mathbb E\Lambda-\mathbb E[u_1^{\mathsf T} C_1 u_1]
                                   \lesssim c\sqrt{\tau_R}.
$$
此式只是用 $\sum_i h_i A_i(1)$ 的总方差。尤其在这组报告上，$F$ 的均值几乎不变，尽管按等权体积计算所损的精度趋零。不能把这个结论当作 (2) 的输入，逐点精度的最小值可由极少位置决定。
