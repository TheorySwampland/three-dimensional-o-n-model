# Q1　路径补偿的二阶等式

沿用[剩余磁化](radial.md)的记号。写 $n=N-1$，$\Pi=I-uu^{\mathsf T}$，将 $F$ 分解为
$$
   F=T I+\Delta uu^{\mathsf T}+u z^{\mathsf T}+zu^{\mathsf T}+C,
   \qquad z=\Pi Fu,\qquad C=\Pi F\Pi-T\Pi .
$$
$C$ 是横向无迹部分，$\|C\|^2=\operatorname{tr} C^2$。令 $F_2$ 为把 $w_e$ 改成 $w_e^2$ 并令全部 $c_i=0$ 后的同类矩阵，$\Delta_2$ 是它的纵横差。记 $D=1-B$。

## 一　结论

对 $N\ge4$ 和任意有界 Borel 函数 $g$，或对 $N=3$ 和 $g=1$，有
$$
\boxed{\begin{aligned}
 \mathbb E'[g(R') W^2]
 =\mathbb E\Bigg[g(BR)\bigg(&D^2\Delta^2+\frac{4BD}n|z|^2\\
       &-\frac{2\,[2D-(1-1/n)D^2]}{(n-1)(n+2)}\|C\|^2
       +\frac{D}{V}\Delta_2\bigg)\Bigg] .
\end{aligned}}                                                       \tag{1}
$$
尤其 $g\ge0$ 时，横向无迹部分有确定的扣减。右边的自旋读数都在未删路的原模型上计算。

## 二　两次变边强

沿[剩余磁化式 (2)](radial.md)的线性变化 $\beta_e(t)=\beta_e(1+t w_e)$，在两侧的未归一化积分都乘 $\exp(t\sum_i c_i)$。则路径和剩余自旋联合权在零处的对数导数除以 $V$ 恰为 $W+S'$，原自旋一侧为 $S$。令 $W_2=V^{-1}\sum_e w_e^2P_e$。对剩余磁化分布等式二次求导，再对[一次矩式 (1)](radial.md)第三行的未归一化等式一次求导，得到
$$
 \begin{aligned}
  \mathbb E'[g(R')((W+S')^2-W_2/V)]&=\mathbb E[g(BR)S^2],\\
  \mathbb E'[g(R') S'(W+S')]&=\mathbb E[g(BR)(S-D\Delta)S].
 \end{aligned}
$$
第二行在变动的测度下始终用零处选定的固定测试矩阵系数。第一行使用路径权对数二阶导数为 $-\sum_e w_e^2P_e$。再由[路径一步矩](radial.md)换掉 $W_2$，得
$$
 \mathbb E'[g(R')W^2]
 =\mathbb E[g(BR)(D^2\Delta^2+D\Delta_2/V)]
  +\mathbb E'[g(R')(S')^2]-\mathbb E[g(BR)(S-D\Delta)^2].          \tag{2}
$$

## 三　从可观测的轴恢复迹的平方

先取 $g(x)=x^p$，$p$ 为非负整数。按指标展开 $(S')^2$。对每对指标 $i,j$，通过正交对称把它们转到标签轴 $X$ 的正交补中。若 $p>0$，将 $R'$ 分成这些不同指标上的平方和及余下的平方模。把后者的 $k$ 次幂换成余下任一轴的 $2k$ 次幂除以余下维数的球面单轴矩。此替换在积分内成立，因为 $F'_{ii}F'_{jj}$ 不动，余下方向均匀。至多需三个不含 $X$ 的坐标。$p=0$ 时只需两个。故可对各项使用删路等式，所得为原自旋按 $M_X^{2q}$ 倾斜后的相应矩。

独立抽均匀 $N$ 维单位向量 $a$ 和前述 $B$。对任一组不含 $X$ 的指标，按 $M_X^{2q}$ 倾斜后的 $u$ 在这些指标上的联合分布等于 $\sqrt B a$ 在同一组指标上的分布。事实上这些坐标平方之和的各阶矩乘上 $(N/2)^{\uparrow k}/(N/2+q)^{\uparrow k}$，方向仍均匀，且与 $R,T,\Delta,|z|^2,\|C\|^2$ 独立。于是均值坐标按 $\sqrt{BR}\,a$ 计算。

令 $h=I-Baa^{\mathsf T}$。给定原自旋相对均值轴的形状，按绕轴的均匀转动平均，$F_{ij}$ 的均值为
$$
                  G_{ij}=T\delta_{ij}+B\Delta a_i a_j .
$$
两项 $F_{ij},F_{kl}$ 的乘积均值等于 $G_{ij}G_{kl}$ 加上
$$
\begin{aligned}
 &\frac{B|z|^2}n
  (a_i a_k h_{jl}+a_i a_l h_{jk}+a_j a_k h_{il}+a_j a_l h_{ik})\\
 &+\frac{\|C\|^2}{(n-1)(n+2)}
  (h_{ik}h_{jl}+h_{il}h_{jk}-2h_{ij}h_{kl}/n).                     \tag{3}
\end{aligned}
$$
横向向量的二次平均是 $|z|^2/n$ 乘横向度量，向量与矩阵的混合项因横向反号平均为零。横向无迹矩阵的二次平均可在横向基中直接算。反号消去有奇数指标的项，置换只留同一对角的平方、异对角之积和非对角的平方，四十五度转动给第一项等于第二项加两倍第三项。零迹和平方范数即定出 (3) 的常数。将横向度量 $\delta_{ij}-u_i u_j$ 代为 $h_{ij}$ 得所列公式。

至此可把 (3) 当成全 $N$ 维的代数公式求迹。理由是每一对 $i,j$ 的对角乘积公式只依赖 $a_i,a_j$，对余下轴的平均可逆转本节开头的替换，复原 $(BR)^p$。不需要 (3) 延拓到全维后仍是正协方差。两次取迹时 $G$ 给 $(S-D\Delta)^2$，第一行给 $4B|z|^2 a^{\mathsf T}ha/n$，第二行的括号给
$$
     2\{\operatorname{tr}h^2-(\operatorname{tr}h)^2/n\}
       =2\{n+D^2-(n+D)^2/n\}.
$$
因 $a^{\mathsf T}ha=D$，代入 (2) 得 (1)。紧区间矩确定即给四分量及以上的任意有界测试。三分量时没有声称能在给定 $R'$ 后取二阶矩。

## 四　回到配对图的净步数

在[横向二次型](quadratic.md)的设置取 $w_e=1,c_i=-\lambda_q$，$g=1$。全图期望为 $\mathbb E_q$。照该文记 $t_i=2v_i/(N+2n_i)$ 及 $\tau=\sum_i t_i$。则
$$
\begin{aligned}
 &\frac{\mathbb E_q[(P-\lambda_q\tau)^2]}{V^2}
 +\frac{\lambda_q^2}{V^2}\mathbb E_q\sum_i
                   \frac{2t_i(1-t_i)}{N+2n_i+2}\\
 &\quad +\mathbb E\left[\frac{2[2D-(1-1/n)D^2]}{(n-1)(n+2)}\|C\|^2\right]\\
 &=\mathbb E[D^2\Delta^2]+\frac{4}{n}\mathbb E[BD|z|^2]
      +\frac{\mathbb E_q P}{V^2}.                                    \tag{4}
\end{aligned}
$$
给定路径后将各剩余自旋写成半径乘均匀方向，固定半径再展开剩余相互作用。半径平方的原先验是 $\operatorname{Beta}(N/2,v_i)$，$v_i=0$ 时恒为一。剩余图在点 $i$ 有 $n_i-v_i$ 对，故给定全图后半径平方相互独立，第一参数加 $n_i-v_i$，损失的均值和方差恰为 $t_i$ 和 $2t_i(1-t_i)/(N+2n_i+2)$。这给 $\mathbb E'W^2$，右端最后一项由 (2) 中 $W_2=P/V$ 得到。

特别地，$\mathbb E\Delta=0$，$\mathbb E_q(P-\lambda_q\tau)=0$。有与 $q,V$ 无关的常数 $c_N>0,C_N<\infty$，使
$$
 \frac{\operatorname{Var}_q(P-\lambda_q\tau)}{V^2}
       +c_N\mathbb E\|C\|^2
 \le\operatorname{Var}_{\mathbb E}\Delta+
       \frac{C_N}{q}\mathbb E|z|^2+\frac{3\beta}{V}.                 \tag{5}
$$
这里用 $2D-(1-1/n)D^2\ge D$、$\mathbb E D\ge2/(N+2)$、$\mathbb E BD\le N/(2q)$ 及 $\mathbb E_q P\le\mathbb E_q K\le3\beta V$。最后一个界由真实总副本数的自旋导数表示。矩阵 $F$ 本身由[系数界](quadratic.md)在紧逆温区间一致有界。

因此净步数的涨落中，纵横混合项的代价有 $1/q$ 因子，横向无迹涨落可放在受控制的一侧。没有类似的小因子乘在纵横差本身的方差前。且这里估计的是同一标签律下路径步数减访问补偿的方差，实际热导数还涉及不同标签律下总副本数的均值差。尚不能由 (5) 推出重入不可能。
