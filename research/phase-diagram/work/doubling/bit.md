# 有限个位的标量增益与每次揭示的环境差

研究推导，待复核。接[正场下的真实变温式 (4)](balance.md#真实温度和环境变化)。这里给[自环比较](self.md)的一个定量替代。在每点 $i$ 给定 $X_i$ 后再读 $n_i$ 个独立的 Bernoulli 位，成功概率 $X_i^2$，不同点也条件独立。保留原来的横向全部配对数 $v_i$。若其中成功 $k_i$ 次，则给定记录后，单点先验的符号公平，平方 $u_i=X_i^2$ 独立服从
$$
         \mathrm{Beta}(a_i,b_i),\qquad
          a_i=\tfrac12+k_i,\quad
          b_i=\tfrac{N-1}2+v_i+n_i-k_i .
$$
在给定记录后的 Gibbs 律中还要乘上原标量的边和场。记录本身在真实自旋律上读取。各点读取顺序可以任意预定。

## 单点系数

对任意 $a,b>0$ 的同类对称先验，在标量铁磁图中用[缩放导数](self.md#一维先验的统一界) $L_i$，则任意坐标单项式 $F$ 满足
$$
                     L_i\ge(a+b+1)\operatorname{Cov}(F,u_i)\ge0 .    \tag{1}
$$
仍取两个独立平方 $u,v$ 及
$$
       K=(u-v)^{2r+1}P_k,\qquad
          P_k=\tfrac12[(\sqrt u+\sqrt v)^{2k}
                                  +(\sqrt u-\sqrt v)^{2k}],
       \quad D=u\partial_u-v\partial_v.
$$
按[同一双副本判据](self.md#一维先验的统一界)只需证
$\mathbb E DK\ge(a+b+1)\mathbb E[(u-v)K]$。Beta 分部给出
$$
   (a+b)\mathbb E[(u-v)K]
     =\mathbb E\left[(u(1-u)\partial_u-v(1-v)\partial_v)K\right].
$$
余下的微分为
$$
    (u^2\partial_u-v^2\partial_v)K
           =\tfrac12(u+v)DK+\tfrac{2r+1+k}2(u-v)K.
$$
由 $P_k$ 的对称性和非负系数，$(u-v)D P_k\ge0$，且 $(u+v)^2\ge(u-v)^2$，故后一个显示式至少是 $(2r+1+k/2)(u-v)K$，即证 (1)。

令 $\beta_+$ 为所用逆温区间上端。则只要每个 $n_i\ge n$ 且
$$
          n>3\beta_+-N/2,\qquad
          \epsilon=1-\frac{1+3\beta_+}{N/2+n+1},
$$
就有 $\epsilon>0$，并得到[全环境补偿式 (2)](self.md#不改变原图)的相同比较，记录换成本页的位和 $v$。确实 $a_i+b_i=N/2+v_i+n_i$，用 (1) 逐点代入即可。例如在可能失序的正温区，以[球形界](../erosion/spherical.md)和[实际磁化比](../inequality/ratio.md#零场核的下界)给出的上端
$\beta_+=(N-0.3406^2)/(6(1-0.3406))$ 即可。三、四分量在不读位时已有[更大的单点系数](balance.md#一份固定环境上的响应)。

## 一位的精确变化

用 $\mathcal F$ 表示当前记录，$\mathcal F^+$ 多读 $i$ 处一位。$\mathbb E_t(\cdot\mid\mathcal F)$ 是场 $t$ 的标量条件期望，$\nu_t$ 是相应记录律；下文的下标 $0$ 或 $h$ 在两种记录上含义相同。置
$$
 \begin{aligned}
   p_t&=\mathbb E_t(u_i\mid\mathcal F),\qquad \Delta_i=p_h-p_0\ge0,\\
   J_{\mathcal F}&=V^{-1}\mathbb E_0(Q_X\mid\mathcal F),\qquad
                     D_{\mathcal F}=\nu_h J_{\mathcal F}-\nu_0 J_{\mathcal F},\\
   Q_X&=\beta U_X-\lambda R_X .
 \end{aligned}
$$
非负号只用标量 Griffiths，给定 $\mathcal F$ 时两场使用同一先验。则
$$
 \boxed{\quad
       V(D_{\mathcal F^+}-D_{\mathcal F})=
        \nu_h\left[
          \frac{\Delta_i\,\operatorname{Cov}_0(Q_X,u_i\mid\mathcal F)}
                    {p_0(1-p_0)}\right].
       \quad}                                                        \tag{2}
$$
事实上若读到 $B\in\{0,1\}$，则
$$
    V(J_{\mathcal F^+}-J_{\mathcal F})
        =(B-p_0)\frac{\operatorname{Cov}_0(Q_X,u_i\mid\mathcal F)}
                         {p_0(1-p_0)} .
$$
无场下增量均值为零；有场下读数成功率变成 $p_h$，给出 (2)。在无场下这些条件均值构成鞅，有场下的漂移正是右边的读数。特别地，若 $\mathcal F$ 已有足够的位使 (1) 的系数在每点至少为 $\lambda$，则
$$
          \operatorname{Cov}_0(Q_X,u_i\mid\mathcal F)\ \ge -p_0 .
$$
这是在所有点用 (1) 取 $F=u_i$ 再求和。自身缩放有一份 $p_0$，边的缩放合为 $\beta U_X$。

## 同一串位的费用

从一份初始记录 $\mathcal F_0$ 读到 $\mathcal F_m$，各步按当时记录取 $p_t,\Delta_i$。似然比沿这串位的相对熵增量为
$$
 \begin{aligned}
   \sum_{\rm 步}\nu_h
      \left[p_h\log\frac{p_h}{p_0}+
         (1-p_h)\log\frac{1-p_h}{1-p_0}\right]
      &\le V(h M-P),\\
   \sum_{\rm 步}\nu_0
        \left[\frac{\operatorname{Cov}_0(Q_X,u_i\mid\mathcal F)^2}
                           {p_0(1-p_0)}\right]
      &\le \operatorname{Var}_0(Q_X).
 \end{aligned}                                                       \tag{3}
$$
第一式由相对熵链式法则及只在 $X$ 加场，给定完整自旋后的记录核没有变动。第二式是上式鞅增量的平方和。若不读原横向图，只对原模型读位，(2)、(3) 的等式和费用仍成立，此时不额外断言 $\Delta_i\ge0$。

第二行与 (2) 外层的场不同。尚不能将两行直接按 Cauchy 当作同一测度下的积分，也没有由增位估计控制原横向图本身的负部。
