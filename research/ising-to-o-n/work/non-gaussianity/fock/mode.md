# 只在余下空间模式上比较真实小场

**研究推导，待复核。** 沿用[一个标量观测](one.md)的临界态及全部假设，取两侧磁窗 $U=U_R$、带内表 $X$、零场协方差 $V=\operatorname{Cov}_0(X,X)$ 和 $t,k,l,d$。在预定空间上读完报告以后，最后一份标量产生的两次真实小场差及其响应差都可以避开原图全部宏观模式。选取该空间用[多份精确面窗的总变差](../onset/project.md#薄带与结论)。

## 先给出一个线性报告

记 $P$ 为 $X$ 空间上预定的正交投影，$p=\operatorname{rank}P$。假设
$$
       p=o(k),\qquad
       \|\mathbb E[U\mid P(\sqrt t X+Z_0)]\|_2=o(1),
          \qquad Z_0\ \text{为独立标准高斯}.
                                                                    \tag{1}
$$
在[先报告的空间](frame.md#在所余空间报告)中用 $P$。真正物理实场 $H,H'$ 都有 $t X+\sqrt t Z_0$ 的边缘律。两者不要求独立，且
$$
                    P H=P H',\qquad
        P u=0 \quad (\lambda>0).
$$
记 $M(h)=\mathbb E_h X$、$F(h)=\mathbb E_h U$，下标只表示加 $h\cdot X$ 的原图。两份场的差记为 $D=H-H'$，两份带内均值的差为 $v=M(H)-M(H')$。

在概率下极限严格为正的事件上，以下各式同时成立。
$$
 \boxed{\begin{gathered}
     |F(H)-F(H')|\ge c,\qquad
             \max_i (|H_i|+|H'_i|)=O(\sqrt{t\log R}),\\
     D\in\ker P,\quad
       \frac{|D|^2}{t k}\longrightarrow\infty,\qquad
      \frac{t\,D^\top v}{|D|^2}\ge1-o(1),\\
     \frac t k\,|v|^2\longrightarrow\infty,\qquad
                         |P v|^2=o(k/t).
 \end{gathered}}                                                     \tag{2}
$$
这里和下文在事件上的消失量、发散下界可取确定序列。$D^\top v$ 正是两份加场 Gibbs 态的相对熵按两个方向求和，因为两个密度相对原图都只含带上的线性项。第三个量级里的 $k/t\asymp R/(\log R)^2$ 与 $l$ 的选取幂无关。

事实上，[两次补读 (4)](one.md#多质量要求的标量变化)仍适用，因为起始预测的二阶矩由 (1) 趋零。由 $D=\sqrt\lambda(Y-Y')u$ 和该处区间平均，
$$
               D^\top v=(1+o(1))(Y-Y')^2
                           =(1+o(1))|D|^2/\lambda .
$$
再用 $\lambda\le t$ 和 Cauchy，即得除最后一项以外的结论。最后一项还有联合律下的估计
$$
               \mathbb E |P v|^2\le4p/t .
$$
因为 $M(H)=\mathbb E[X\mid H]$，而 $P H=P H'$。两端的 $P M$ 分别与 $P H/t$ 比较，误差平方均值至多 $p/t$，这是把 $P(X-H/t)$ 条件平均。故 (1) 第一项即足够。

## 剩余秩一二次作用中的协方差

仍取[部分标量精度 (5)](one.md#只补读开头一小段)的 $\sigma=2\lambda^2/(t k)$。给定资料，$\mathbb E^s$ 表只补读精度 $s$ 的后验，$0\le s\le\sigma$。写
$$
          B_s=\operatorname{Cov}^{s}(U,X),\qquad
                     C_s=\operatorname{Cov}^{s}(X,X).
$$
则在原报告的联合平均下
$$
     \boxed{\quad
       \mathbb E\!\left[\sigma\int_0^1
          \big(|u^\top B_{a\sigma}|^2+|P B_{a\sigma}|^2\big)\,da\right]
                     \to c_*,\qquad
       \sup_{0\le a\le1}
          \mathbb E[\sigma\,\operatorname{tr}(P C_{a\sigma})]
                    \le 2p/k .
              \quad}                                               \tag{3}
$$
首式中单独的投影项至多 $C p/k$。这里 $c_*$ 是 $U$ 的真面预测方差极限。即使事先给定了报告，(5) 中用好子带的平均仍然成立。积分的初始项只减去 (1) 中的预测平方均值。

为证投影项，$s=a\sigma$ 时的后验包含了初始 $P$ 报告 $P H/t$，故
$$
  \operatorname{tr}(P C_s)
      \le \mathbb E^s|P(X-H/t)|^2,\qquad
     |P B_s|^2\le \mathbb E^s[U^2]\,\operatorname{tr}(P C_s).
$$
$P(X-H/t)$ 无条件为协方差 $P/t$ 的高斯。取二阶及四阶矩，应用 $U$ 的四阶矩界及 $\sigma\le2t/k$ 即得 (3)。这个估计不以 $B_s$ 的方向为预定。

## 初始磁核的紧性

暂取带的切向范围为 $[-MR,MR]^2$，固定 $M$。记 $n=2d+1$。先在每个法向层均用同一切向窗 $a(i'/R)$，所有分量分别使用。对每个 $\epsilon>0$ 存在有限张这样的光滑窗，它们的线性张成所给的正交投影 $P$ 满足
$$
           \limsup_R
       \frac{\|(I-P)V(I-P)\|_{\rm op}}{n R^2 g_R}\le\epsilon .
                                                                    \tag{4}
$$
若每张窗换成充分小的确定平滑扰动，保持在切向方片内，仍有 (4)，只需先将目标常数换成 $\epsilon/2$。

首先舍去切向距小于 $\delta R$ 的项。按[薄窗的二点上界](../replica/roughend.md#无时间标记的输入)，除以 $nR^2g_R$ 后每行绝对和至多 $C_M(\delta+1/R)^{2-\rho}$。这一步只用任意两个高度差面对齐时的最坏估计。余下的 $V/g_R$ 在切向分离的紧集上一致趋于面核 $G(0,x'-y')$ 乘颜色单位阵。可用连续截断。后者在固定方片上可按上确界范数以有限个连续函数乘积逼近，连续函数可在二次范数中用方片内部光滑窗逼近。对乘积项最后一步用秩一矩阵的范数公式和离散二次范数收敛。因此先取 $\delta$ 足够小再取有限光滑窗即可。改变这些光滑窗以后，用相同系数的乘积核逼近，误差因二次范数的扰动而连续。

先取线性无关的切向窗基，再给每张窗乘同一份在 $(-1,1)$ 紧支的光滑法向截断 $\chi(i_1/d)$，让 $\chi$ 与一的二次范数差充分小，且法向积分非零。乘积核的同一估计仍给 (4)，法向平均后的窗线性无关。按[扰动后精确投影 (2)](../onset/project.md#薄带与结论)取趋零的确定光滑扰动，所有颜色同时使用。所得磁坐标的精确值决定 $P X$，因而用独立噪声和条件 Jensen 即有 (1) 次式。

现在令 $M=M_R\uparrow\infty$ 足够慢，同时 $p=o(k)$，在 (4) 右端得到 $o(1)$。在[带外窗的复原](one.md#末参数导数)中只用 $M_R\to\infty$ 及 $M_R\le\log R$。对角前可要求每个固定 $M$ 的截断误差至多 $O(1/M)$ 的平方均值，再作对角。因而在 (2) 的事件上，对 $w=D,v$ 都有
$$
             \frac{w^\top V w}{nR^2g_R\,|w|^2}\longrightarrow0.     \tag{5}
$$
对 $v$ 使用投影误差时可在对角中要求 $C_M p/k\to0$，$C_M$ 取为该固定方片上整个归一化 $V$ 的算子范数上界。由 $\mathbb E|Pv|^2\le4p/t$，这保证所舍去方向的能量也消失。至此未将 (5) 的尺度缩小到 $1/t$，也未排除小实场时两点的非线性放大。
