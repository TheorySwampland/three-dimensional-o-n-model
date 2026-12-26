# 用稀疏横向自旋读出刚度所必需的同号荷大根

**研究推导，待复核。** 取三维最近邻球面铁磁，固定有限 $N\ge3$、$\beta>0$。在边长 $L\ge4$ 的偶周期立方体上给第一轴加齐次实场 $0<h\le1$，$X,Y,W$ 为三个正交实轴。记 $V=L^3$，$M_L=\langle X_0\rangle$。下文先对给定场强取周期热力学极限，最后才可令 $h\downarrow0$。

## 观测与带符号的源

取任一实点表 $f$，令 $A_{ij}=\beta(f_j-f_i)$ 于最近邻有向边，其余为零。写
$$
 B=\sum_{\{i,j\}\text{ 相邻}}(f_j-f_i)^2>0,\qquad
 \Gamma(f)=hM_L\sum_i f_i^2-h^2\left\langle\left(\sum_i f_iY_i\right)^2\right\rangle .
$$
设 $\|A\|_{\rm op}\le C_0$ 且 $B\ge c_0 V$。$0<p\le1$，在各点以概率 $p$ 独立观察 $Y_i$，观察指标为 $I_i$。给定全部观察 $\mathcal R=(I_i,I_iY_i)_i$，置
$$
 U_i=I_iY_i/p,\quad v=A U,\qquad z_i=X_i+\mathrm iW_i,
 \qquad
 P_{\mathcal R}(t)=\left\langle\exp\left(t\sum_i v_i z_i\right)
                                      \,\middle|\,\mathcal R\right\rangle .
$$
对每份记录有实数列 $(\lambda_j)$ 和实数 $c$，使
$$
 P_{\mathcal R}(t)=e^{ct}\prod_j(1+t\lambda_j),\qquad
         |c|+\sum_j|\lambda_j|\le\sum_i |v_i|m_i ,
 \qquad m_i=\langle X_i\mid\mathcal R\rangle .                         \tag{1}
$$
下文的大根指 $|\lambda_j|$ 大，即 $P_{\mathcal R}$ 的相应零点靠近原点。

写 $\mathbb E$ 为自旋与观察的共同平均。对任意 $H\ge1$，
$$
 \boxed{\begin{aligned}
 \Gamma(f)/B
     &\le C\left(M_L^2/p+H M_L\right)
             +\frac1B\mathbb E\sum_{|\lambda_j|>H}\lambda_j^2,\\
    \frac1B\mathbb E\sum_j |\lambda_j|&\le C M_L,\qquad
    \frac1B\mathbb E\sum_j \lambda_j^2\le C(1+M_L/p).
 \end{aligned}}                                                     \tag{2}
$$
还有 $|\lambda_j|\le C/(p h)$。常数可以依赖 $c_0,C_0,\beta,N$。第一行在稀疏观测时的代价用的是 **$M_L^2/p$**，第一矩不因抽样放大。

## 从实根到两个角流

给定记录，记
$$
 C_{ij}=\langle X_i X_j-W_iW_j\mid\mathcal R\rangle,\qquad
 D=mm^{\mathsf T}-C.
$$
由[给定横向记录的标签 (2)、(4)](../../../../phase-diagram/work/anisotropy/virtual.md#条件图和一对标签)，
$$
 0\le C_{ij}\le m_i m_j,\qquad D\succeq0,\qquad
           \mathbb E C_{ij}\le M_L^2 .
$$
最后一项用空记录下的同一结论。

为证 (1)，可先对已观察点给有限惩罚 $-b(Y_i-y_i)^2$，再送 $b\to\infty$。有限体积的条件密度在记录内点连续，角积分在 $t$ 紧集上一致有界，因而局部一致收敛。将 $v=v_+-v_-$ 分两组，按[两组非负表的行列式表示](../../../../phase-diagram/work/centerstep/trace.md#二元表示)，有限逼近的归一矩母函数为
$$
        \det(I+t(R-T)),\qquad R,T\succeq0 .
$$
这里用[同号荷的稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，真实场在 $z,\bar z$ 两个源中各占 $h/2$，附加的 $t v$ 只加在 $z$ 一侧。正负组的偏导数给 $\operatorname{tr}(R+T)\to\sum_i |v_i|m_i$。故实特征值绝对和有该上界。按模递减取子列极限，略去前 $k$ 项后余下平方和一致是 $O_{\mathcal R}(1/k)$，故乘积至多另留实线性指数。一次迹差在尾部的极限即为 $c$，也被尾部绝对和所控。这给 (1)。若 $|t|\|v\|_\infty<h/2$，两类荷源实部都为正，先有限惩罚再由 Hurwitz 得极限仍无零点，故 $|\lambda_j|\le 2\|v\|_\infty/h\le C/(ph)$。

取 (1) 在零点的二阶对数导数，有
$$
    \sum_j\lambda_j^2=v^{\mathsf T}Dv,\qquad
    \sum_j\lambda_j^2-(m\cdot v)^2=-v^{\mathsf T}Cv .                \tag{3}
$$
根和可测，例如按离原点由近到远、等距时先取正实零点的次序，重根照计。对第一矩，将 (1) 右侧逐项放大为 $\sum_{ij}|A_{ij}| I_j m_i/p$，再用条件期望及观察指标与原图独立，平均为 $M_L\sum_{ij}|A_{ij}|\lesssim B M_L$。

在 $XY$ 平面将边转过 $t(f_j-f_i)$，用逐点换元把旋转移到场腿，负二阶对数导数为 $\Gamma(f)$。在 $WY$ 平面作相同的旋转，场项不动，负二阶导数为零。参见[两种转动的差 (3)](../../../../phase-diagram/work/disorder/slice.md#两个转动的差)。把两份边二阶式相减得到
$$
 \Gamma(f)
    =\sum_{\{i,j\}\text{ 相邻}}\beta(f_j-f_i)^2\,\mathbb E C_{ij}
      -\left\langle (X^{\mathsf T} A Y)^2-(W^{\mathsf T} A Y)^2\right\rangle .
                                                                    \tag{4}
$$
所求是任意势差的式子，未把常边偏移直接当成环面梯度。

## 抽样只改对角

固定自旋先平均指标，
$$
 \begin{aligned}
 \mathbb E[v^{\mathsf T}C v]
   &=\left\langle(X^{\mathsf T} A Y)^2-(W^{\mathsf T} A Y)^2\right\rangle
                                  +(p^{-1}-1)Q,\\
 Q&=\sum_{i,j,k} A_{ik}A_{jk}
                  \left\langle (X_i X_j-W_iW_j)Y_k^2\right\rangle ,
               \qquad |Q|\le C B M_L^2 .                           \tag{5}
 \end{aligned}
$$
确实在平均前先把 $C$ 换回实际自旋乘积。最后一级用给定 $Y_k$ 后 $C_{ij}\ge0$，从而该期望在 $[0,M_L^2]$ 中。$\sum_k(\sum_i|A_{ik}|)^2\lesssim B$，因为每列至多六项。

将 (3)、(5) 代入 (4)，得到更精确的式子
$$
     \left|\Gamma(f)-
      \mathbb E\left[\sum_j\lambda_j^2-(m\cdot v)^2\right]\right|
                                  \le C B M_L^2/p .                  \tag{6}
$$
去掉负项，$|\lambda_j|\le H$ 部分用第一矩，即得 (2) 第一行。为验第二矩，条件 Jensen 及同一抽样计算给
$$
 \mathbb E(m\cdot v)^2
 \le\left\langle(X^{\mathsf T}A Y)^2\right\rangle+
          (p^{-1}-1)\sum_k
               \mathbb E\left[Y_k^2
                  \left(\sum_i A_{ik}\langle X_i\mid Y\rangle\right)^2\right].
$$
这里先放大至完整 $Y$ 记录，第一项再用一次 Jensen。完整记录下 $0\le\langle X_i\mid Y\rangle\le1$，最后一和至多 $C B M_L$。又 $0\le\Gamma(f)\le C B$，$\langle(X^{\mathsf T}A Y)^2\rangle\le C B$，由 $XY$ 的边式及横向二点非负得到。代回 (6) 完成证明。

## 体刚度与化学势

取 $q=2\pi/L$，$f_i=\sin(q i_1)/(2\sin(q/2))$，则 $B=V/2$，算子范数条件成立。$\Gamma(f)/B$ 的极限是
$$
          \rho(h)=\tfrac12 h^2\sum_x x_1^2\langle Y_0Y_x\rangle_h
$$
由[单频率极限](../../../../phase-diagram/work/disorder/slice.md#只对一根时间轴开窗)及正场一致指数尾。写 $M=M(h)$。任取 $0<\epsilon<1$，可用
$$
               M^{2-\epsilon}\le p\le1,\qquad H=M^{-1+\epsilon}
$$
得到
$$
 \boxed{\qquad
       \rho(h)\le C M^\epsilon+
         \limsup_{L\to\infty}\frac2V\mathbb E
                \sum_{|\lambda_j|>M^{-1+\epsilon}}\lambda_j^2 .
 \qquad}                                                           \tag{7}
$$
这些大根的预期个数除以体积至多 $C M^{2-\epsilon}$。若取 $p\ge M$，第二矩每点有界。因此对任意一种这样的取法，只要能再得某个统一的 $2+\delta$ 阶绝对矩和每点有界，$\rho(h)$ 就有 $M$ 的正幂上界。

在零磁化点，若 $N=3,4$，由[平板比较 (1)](../../uniform-phase-diagram/ordering/slab.md)和[磁化正幂](../../../../phase-diagram/work/anisotropy/modulus.md)可取 $h=\sqrt t$，于是
$$
       2g(t)/t^2\le \rho(\sqrt t)+C t^{1/3}.
$$
从而上述高阶矩条件将推出 $g(t)\lesssim t^{2+\eta}$。本页没有证明所需的大根尾界，也未在 $N\ge5$ 使用这一步平板比较。
