# 只测边读数的半径及固定半径的余项

**有限图推导，待复核。** 记号采用[单角和双角的同图观测](posterior.md)。单角实验取 $W_e^0=Y_e+a_e$，写成 $W_e^0=R_e e^{\mathrm i\eta_e}$。本页的半径 $R_e$ 是复高斯读数的模，与条件 Ising 中的逐点自旋振幅不同。

## 细分图

记 $D^r$ 为将每条边 $e=(i,j)$ 细分一次的图，新点 $p_e$ 到 $i,j$ 各接一条强度
$$
                        t_e=2a_e r_e
$$
的边。由[两个实验](posterior.md#两种实验)，单角实验给定 $\theta,w$ 的联合密度正比于
$$
   \exp\!\left(\sum_e t_e[\cos\eta_e+
                             \cos(\theta_i-\theta_j-\eta_e)]\right)
                    \prod_e 2 r_e e^{-r_e^2}\,dr_e\,d\eta\,d\theta ,
$$
其中各角均按 Haar 概率积分。改变量 $\theta_{p_e}=\theta_j+\eta_e$，给定 $R=r$ 后恰为 $D^r$ 的普通零场 XY。因此
$$
 \begin{aligned}
 \Pr(R\in dr)&=(L_D)^{-1} Z^{\rm XY}_{D^r}
                                           \prod_e 2r_e e^{-r_e^2}dr_e,\\
 E[\operatorname{Re}\chi_X(\theta)\mid R]&=C_{D^R}(X).
 \end{aligned}                                                      \tag{1}
$$
双角观测的全部半径也有相同的律，因为[去掉一份角](posterior.md#三个磁矩)不改每个模。若把 $w$ 看作双角实验的观测，则还得到
$$
             E_\rho[|m_X(W)|^2\mid R]= C_{D^R}(X).                  \tag{2}
$$
确实给定 $W$ 后两份角独立，$\chi_X(\alpha-\beta)$ 的条件均值为左侧的被积量。去掉 $\beta$ 后在单角实验中只给半径，得右侧。

## 可用的随机序

(1) 的半径律满足 FKG 格条件。用链式法则，不同半径间的混合对数导数是两组半边能量的协方差乘 $4a_e a_f$，由 Ginibre 非负。可先在正紧区间用网格逼近，再按支配收敛去掉截断，因为有限图配分至多是半径线性和的指数乘常数。各 $C_{D^r}(X)$ 对半径递增，亦由 Ginibre 给出。于是对任意两表 $X,P$，
$$
       \operatorname{Cov}\big(C_{D^R}(X),C_{D^R}(P)\big)\ge0 .        \tag{3}
$$

若 $E\supset D$，在 $E$ 的单角或双角实验中只看 $D$ 各边的半径，则这些半径的联合律随机支配 (1) 中的 $D$ 图律。确实给定额外的边半径，将 (1) 的密度乘以细分图添边前后的配分比再归一，就是大图的相应条件律。该比值随 $D$ 中的半径递增，因为对任一旧半径微分对数，所得为有无额外边的对应半边能量均值之差乘非负常数。故由小图的正关联得到支配，再平均即可。

## 固定半径的余项

用 $\mathcal A$ 表在 $D^r$ 上给出每条边的一枚半边角差 $\theta_{p_e}-\theta_j$ 的资料。置
$$
    C_r(X,P)=\operatorname{Cov}_{D^r}\left(
       E[\operatorname{Re}\chi_X\mid\mathcal A],
       E[\operatorname{Re}\chi_P\mid\mathcal A]\right).
$$
由 (1) 与全协方差公式，[三磁矩的差 (3)](posterior.md#三个磁矩)恰为
$$
        B_D(X,P)-C_D(X)C_D(P)
           = E C_R(X,P)+
                    \operatorname{Cov}\big(C_{D^R}(X),C_{D^R}(P)\big).
                                                                    \tag{4}
$$
第二项已有 (3)。以下给出第一项的无高斯表示。

写 $\mathbb T^D$ 为各有向边的角表，$H$ 为所有顶点角梯度构成的子群。令 $U,V$ 为两份半边角，分别按 $\theta_{p_e}-\theta_j$ 与 $\theta_{p_e}-\theta_i$ 定向。因此 $U-V\in H$。给定 $b=U+H=V+H$ 后，$U,V$ 独立同律，都在 $b$ 上按
$$
                   \exp\!\left(\sum_e t_e\cos u_e\right)
$$
相对于该陪集的 Haar 概率归一。$b$ 的律与这一配分的平方成正比。确实从完整的点角到 $(U,V)$ 是紧群同态，像恰为上述约束子群，先验推前为 Haar 概率，分解后两组半边权各自只读一份数据。

荷表 $X$ 若在某一分量净荷不为零，则相关的条件均值为零。否则可取整数边表 $n$ 使 $e^{\mathrm i n\cdot\nabla\theta}=\chi_X(\theta)$。记 $c_n(b)=E[e^{\mathrm i n\cdot U}\mid b]$。在 $\mathcal A$ 下，
$$
            E[\chi_X\mid\mathcal A]
                 =e^{\mathrm i n\cdot U}\,\overline{c_n(b)}.
$$
特别对 $P$ 同理用 $m$ 标记，有
$$
 \begin{aligned}
 C_r(X,P)
   &= \tfrac12\operatorname{Re} E_b\left[
            c_{n+m}\bar c_n\bar c_m+c_{n-m}\bar c_n c_m\right]\\
   &\hspace{1em} - E_b|c_n|^2\, E_b|c_m|^2 .
 \end{aligned}
$$
在森林上只有一个陪集，直接得到[森林的非负性](posterior.md#一个可以直接验证的情形)。有圈时仅靠各条边半径的随机序没有控制陪集内的角差。这里没有声称 (4) 的两项在一般图上都非负。
