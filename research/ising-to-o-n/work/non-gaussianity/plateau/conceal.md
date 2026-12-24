# 只用外侧振幅取四角，内侧保留两种响应

**研究推导，待复核。** [两条方向上的矩形](bipolar.md)可以在只保留半空间内一块已知振幅的边缘律上选取。全部用来检验相遇的点都可以在另一半空间。对这批点，在给出外侧以后、尚未读它们时，用两份条件均值的增加量取代[两份角响应](corner.md)。这时两种增加可以在几乎所有位置同时有自然单位的下界。四角的对数混合差仍趋零。

## 结论

三维最近邻单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md)、W 和[可积二荷牛顿纪录](selector.md)。保留颜色块 $A,B$，维数 $d,e\le2$，令 $\lambda=d/N,\ c=1-\lambda$，
$$
           x_i=|P_A s_i|^2,\qquad q_i=x_i-\lambda .
$$
选固定闭盒 $S\subset\{x_1<0\}$ 与 $I\subset\{x_1>0\}$，均有内部。用下标 $R$ 表按 $R$ 放大后的格点集。按[正秩一增边](../arrival/polemode.md#固定增边参数)在 $S$ 内取磁窗 $f$ 和张量窗 $h$，两者均非负、非零、光滑紧支。磁窗有 $G(f,f)=1$，$G(x)=|x|^{-1}$。
增边的参数写作 $1-\epsilon$，先按每个固定 $0<\epsilon<1$ 取热力学及格距极限，再送 $\epsilon\downarrow0$。沿所引条件的图列，置
$$
   U=x_{S_R},\quad m_i(U)=\mathbb E[q_i\mid U]\quad(i\in I_R),\quad
        B_R=b_R/\epsilon,\quad t(y)=\tfrac{\alpha}{2}(G*f)(y)^2 ,
                \qquad\alpha=1/\sqrt2 .
$$
记 $p$ 为 $U$ 的密度。存在一列上述有限图、质量有正下界的联合子概率及其四个读数 $U_{00},U_{10},U_{01},U_{11}$，每角的边缘受常数倍原 $U$ 律支配。满足
$$
  U_{10}\wedge U_{01}=U_{00},\qquad U_{10}\vee U_{01}=U_{11},
  \qquad 0\le W_0=\log\frac{p(U_{11})p(U_{00})}{p(U_{10})p(U_{01})}
                         \ \longrightarrow0 .                        \tag{1}
$$
对每个 $i$ 令 $m_i^{ab}=m_i(U_{ab})$。有共同的 $\eta>0$ 使下面四个量对除 $o(|I_R|)$ 个位置外的每个 $i$ 都属于 $[\eta,\eta^{-1}]$，
$$
   \boxed{\quad
       \frac{m_i^{10}-m_i^{00}}{B_R},\
       \frac{m_i^{11}-m_i^{01}}{B_R},\
       \frac{m_i^{01}-m_i^{00}}{B_R},\
       \frac{m_i^{11}-m_i^{10}}{B_R}.
         \quad}                                                     \tag{2}
$$
各处可取依概率收敛，或再限到质量有正下界的子概率上要求一致。特别在二荷纪录指数任意固定 $1<\rho<3/2$ 时，$\sum_{i\in I_R}(m_i^{10}-m_i^{00})(m_i^{11}-m_i^{10})$ 至少为 $c_0 R^3 b_R^2/\epsilon^2\to\infty$。这是**条件均值**的乘积，没有断言按这个数值发生了实际重合。

## 从真实过去读出内侧振幅

取零场全格态下 $M=\sqrt\epsilon\,X_R(f)$，$X_R(f)$ 的单色方差归一为一。用
$$
          T=P_A-\lambda\,\mathrm{Id},\qquad
            J=M^{\mathsf T}TM=c |M_A|^2-\lambda |M_B|^2 .
$$
以下 $\mathbb E_\epsilon$ 为增边律。设 $\mathscr P$ 为 $i_1\le0$ 全部真实自旋。先证
$$
   \lim_{\epsilon\downarrow0}\limsup_R\sup_{i\in I_R}
     \mathbb E_\epsilon
       \left|\,\frac{\epsilon}{b_R}\mathbb E_\epsilon[q_i\mid\mathscr P]
                       -t(i/R) J\,\right|=0 .                     \tag{3}
$$

取 $i/R\to y\in I$，母窗 $\varphi$ 为支在单位球内的光滑概率密度，以 $q_{i,a}$ 表在 $i/R$ 周围用 $a^{-3}\varphi(\cdot/a)$ 的格点平均，权含 $R^{-3}$。取 $a$ 小于 $I$ 到分割面的距离的一半。原零场下，由反射 Cauchy，
$$
   b_R^{-2}\|\mathbb E[q_i-q_{i,a}\mid\mathscr P]\|_2^2
     \le b_R^{-2}\mathbb E[(q_i-q_{i,a})\,\vartheta(q_i-q_{i,a})] .
$$
右侧先送格距极限再送 $a\downarrow0$ 为零，因为互相反射的两个区域留有固定间隙，二荷二点在分离紧区上收敛到常数乘 $G^2$。左侧开根在任意固定高阶仍有一致界，由[单点预测 (3)](../../large-charge/tensorhardy.md#结论)及可积二荷纪录，对平均内每个格点分别使用。增边密度是过去可测的，且固定 $\epsilon$ 后有某个严格大于一次的矩。故在 (3) 的内层极限中可先代 $q_{i,a}$ 再送 $a\downarrow0$。增边密度可以先在有限图施加，再按固定格距取热力学极限。

固定 $a$ 时，$q_{i,a}/b_R$ 在二阶可由普通磁多项式按任意精度逼近。确实[无余项的联合律](selector.md#牛顿平台上的二荷余核消失)给极限 $\frac\alpha2\int\varphi_a(z-y){:\mathbf X^{\mathsf T}T\mathbf X:}(z)\,dz$，其中 $\mathbf X$ 是单位牛顿磁场，取磁场的先平滑后相乘即可逼近。由[半空间预测](../polar/box.md#一个半空间)，给定真实过去后格点的条件均值同样可由过去磁多项式逼近，其极限为所写二次式的高斯条件均值。这里可先在零场证明二阶逼近，再用同样的高矩插值传入固定增边。具体地，可只用二次多项式，格点条件均值有前述高矩界，逼近多项式在先取格距极限以后有一致固定高矩，因其高斯极限在二次混沌且二阶范数有界。

记 $\mathbf X_-(z)$ 为高斯磁场在开正侧的过去预测，其协方差核为 $G(z-\vartheta z')$，在当前区域光滑。故令 $a\downarrow0$ 后，预测趋于 $\frac\alpha2\mathbf X_-(y)^{\mathsf T}T\mathbf X_-(y)$，用到了 $\operatorname{tr}T=0$。这也直接由同一核的连续性得到。由于磁窗在过去，增边后
$$
        \mathbf X_-(y)=\epsilon^{-1/2}(G*f)(y)\,M+\mathbf W_y ,
$$
其中右边的 $M$ 指极限标准高斯向量，$\mathbf W_y$ 是与它独立、在 $I$ 上有一致方差界的高斯向量。二次式乘上 $\epsilon$ 后与 $t(y)J$ 的一次误差为 $O_I(\sqrt\epsilon)$。任意收敛的位置子列都能这样计算，故有 (3)。

## 先投影，再取四角

取 $R_A=\mathbb E_\epsilon[|M_A|^2\mid U]$ 和 $R_B=\mathbb E_\epsilon[|M_B|^2\mid U]$。与[极点恒等量](corner.md#极点上的恒等量)同样有
$$
        R_A-|M_A|^2,\quad R_B-|M_B|^2\longrightarrow0
$$
于所有固定阶，因为[凸恢复](../arrival/rectify.md#高矩与格点应用)的振幅输入可完全取在 $S_R$ 内。$R_A$ 递增、$R_B$ 递减，先给出全表时由两块角图的相关不等式得到，再只给 $U$ 用格条件下的回归单调性。将 (3) 再投到 $U$，得
$$
      \sup_{i\in I_R}
        \mathbb E_\epsilon\left|
          m_i(U)/B_R-t(i/R)(c R_A-\lambda R_B)\right|\to0 .      \tag{4}
$$
固定 $R$ 后可取有限图实现此式。对固定格点集，给出邻接外界后，集内自旋密度对这些外界值和集内值联合连续且严格正。在固定 $R$ 和 $\epsilon$ 时，局部弱收敛经这份有界连续条件密度给出集内密度的一致收敛。再乘局部增边权并积分掉其它自旋及角度，即可传递只给 $U$ 的式子。

在边缘密度上以 $F=R_A-\mathbb E_\epsilon R_A,\ G_1=-R_B+\mathbb E_\epsilon R_B$ 使用[两项各占一边](bipolar.md#不退化的矩形)。它们的极限是相互独立、方差严格正的两项，且有任意固定高矩。交换两条方向后，第一条边 $F$ 的增量与第二条边 $G_1$ 的增量均有统一正下界；平行的边给出相差趋零的同一增量，另外两组增量趋零。可删去小质量使四角上两读数均有统一上界。于是 (1) 成立。用四个边缘的支配对 (4) 在 $I_R$ 上取平均，由 $t$ 在 $I$ 上有正下界即得 (2)。
