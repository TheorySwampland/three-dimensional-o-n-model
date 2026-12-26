# 给出一层振幅以前或以后读取全部竖边格胞

**研究推导，待复核。** 用[端点表](list.md#三份概率)的条件。三维零场最近邻球面，偶周期磁化率端点先取该温度的偶周期热力学极限，固定有限 $N\ge3$，W 和可积二荷纪录。这里选全部 $N$ 根实轴。与在[高斯报告](../onset/report.md#测试可以先看保留的报告)中删去高频相似，下文在真实的离散标号上删去胞内位置。测试可以预先使用每一胞每一轴上的全部条数。

## 振幅与端点

给两层按 $e^{W_I}$ 耦合，$W_I=\sum_iY_i\cdot Y_i'$。保留两份振幅表 $r,r'$，即各轴在全图各点的绝对值。只在竖边将各实轴分别 Taylor 展开。给定条数和位置表 $I$，两层振幅独立，服从同一概率
$$
             d\nu_I(r)=m(I)^{-1}
                 \mathbb E\left[\prod_{a,k} Y_{i_{ak}}^a
                                      \ \middle|\ r\right]d\mathbb P(r).
$$
这里 $m(I)$ 用[该文](list.md#三份概率)的记号，$\mathbb P$ 为初图概率。密度非负，因为各轴给定振幅后是独立零场铁磁 Ising。空分母处任取概率。记所得联合律为 $\mathsf T$，其 $I$ 边缘为 $\mathsf P_R^{(2)}$。

将立方盒分成边长约 $\delta R$ 的二进胞。记 $\mathcal C$ 为各槽所在胞和各型条数。各型槽有均匀随机的顺序，若不关心顺序可只记每胞每轴的条数。令 $F$ 为在各胞内投到 $v$ 限制上的正交投影，$W_F=\sum_{a}(Y^a)^{\mathsf T}F(Y')^a$。在相应的 $e^{W_F}$ 展开中，每个槽位先取胞，再在两边独立按该胞内 $v$ 权求和。给出 $\mathcal C$ 后，双方振幅的共同条件律记作 $\nu_\mathcal C^F$。

有
$$
 \boxed{\begin{aligned}
  &\lim_{\delta\downarrow0}\limsup_R
   \mathbb E_{\mathsf T}
    \|\mathcal L_{\mathsf T}(r,r'\mid\mathcal C)
                    -\nu_\mathcal C^F\otimes\nu_\mathcal C^F\|_{\rm TV}=0,\\
  &\lim_{\delta\downarrow0}\limsup_R\sup_{|a|\le1}
   \mathbb E_{\mathsf T}\left|
        \nu_I(a(\mathcal C,\cdot))-
        \nu_\mathcal C^F(a(\mathcal C,\cdot))\right|^2=0 .
 \end{aligned}}                                                      \tag{1}
$$
第二行的上确界放在期望外。可以在看到各槽所在胞后决定要读哪一项振幅检验。这里未把给定每个实际位置后的振幅律按总变差换掉。

## 带整数条数的指数

按每个胞每一轴分组，组号写为 $l=(B,a)$，$W_l,U_l$ 分别为 $W_I,W_F$ 中该组的项，即
$$
     W_l=\sum_{i\in B}Y_i^a(Y'_i)^a,\qquad
     U_l=Y^a_{v\mathbf1_B}(Y')^a_{v\mathbf1_B}/\pi(B),
                   \qquad \pi_i=v_i^2.
$$
写 $G_{\boldsymbol k}(w)=\prod_l w_l^{k_l}/k_l!$。以下证明
$$
      \lim_{\delta\downarrow0}\limsup_R
       \frac1{Z_{\rm d}}\sum_{\boldsymbol k}
          \mathbb E\left|G_{\boldsymbol k}(W)
                           -G_{\boldsymbol k}(U)\right|=0 ,          \tag{2}
$$
其中这里的 $U$ 表有各组分量的数组，$Z_{\rm d}=\mathbb E e^{W_I}$。求和可包括不满足各轴总次数为偶的条数组。区别于只比较 $e^{W_I}$ 和 $e^{W_F}$，此式先将各组条数固定到具体整数再取绝对值。

先记
$$
    \lim_{\delta\downarrow0}\limsup_R
             Z_{\rm d}^{-1}\mathbb E|e^{W_I}-e^{W_F}|=0 .           \tag{3}
$$
为见此，$W_I-W_F$ 在 $\mathbb Q$ 下按此次序依概率趋零，$\mathbb Q$ 是自旋按 $e^{W_I}$ 倾斜的律。确实用[未缩放余重叠 (2)](../onset/report.md#未缩放的余重叠)转到只加主模的律。在线性化主模后，给定固定 $u$，两份独立实场中的公共中心 $vu/\eta$ 被 $I-F$ 消去。因此均方由 $\|(I-F)K(I-F)\|_{\rm F}^2+o(1)$ 的固定倍上控，见[强场 (2)](pressure.md#初始强场的重叠)。主模之差的权至多一。先限 $u$ 在紧集内，再用谱的平方尾及胞内投影的强收敛即可，后者由[端点重抽](list.md#放回全部胞内位置)的末段给出。最后 $\mathbb E e^{W_F}\le Z_{\rm d}$，按次数作同一矩张量的投影比较即可。因此在 $\mathbb Q$ 下 $e^{W_F-W_I}$ 依概率趋一且均值至多一，给出 (3)。

再证明对固定 $\delta$，只要某轴上有不同胞取异号，则
$$
   Z_{\rm d}^{-1}\mathbb E e^{\sum_l \sigma_l W_l}
       \to0,\qquad
   Z_{\rm d}^{-1}\mathbb E e^{\sum_l \sigma_l U_l}
       \to0,\qquad \sigma_l\in\{1,-1\}.                              \tag{4}
$$
第一式左边在 $\mathsf P_R$ 下等于
$$
       \frac{Z_{\rm m}}{Z_{\rm d}}
       \mathbb E_{\mathsf P_R}\left[L_R(I)^2
                    \prod_{a,k}\sigma_{B(i_{ak}),a}\right],
$$
第二式只须将 $L_R(I)$ 改为 $\bar L_R=\mathbb E_{\mathsf P_R}[L_R\mid\mathcal C]$。这是在胞内按 $\pi$ 做两份独立重抽。对第一式，用[平方密度 (2)](list.md#只读有限个经验坐标)把平方因子换成截断的有限经验坐标函数。对第二式，用同一逼近于给定 $\mathcal C$ 后两次独立重抽的两张表，再将经验坐标函数相乘。两种替换在一次均值下可任意精确。

给定各轴次数，在所用的一份或两份表中，不同槽彼此独立，后者只在同一槽上共享胞号。若用任一固定频率的经验坐标特征函数测试，发生异号的轴在每一槽给出的因子模至多
$$
              \left|\sum_B\pi(B)\sigma_{B,a}\right|+C/\sqrt{n_a} .
$$
第一项对固定分胞有严格小于一的统一上界，因各胞有统一正质量。$n_a$ 趋于无穷依概率，故这份带号测试趋零。相应经验坐标紧，带号测度的总变差由原概率支配，用特征函数唯一性传到一切有界连续测试即得 (4)。

最后在 $\mathbb Q$ 下，固定胞和轴 $l$ 有
$$
   \tau W_l,\ \tau U_l\ \Rightarrow\ \pi_*(B)u_a^2,
                      \qquad W_l-U_l=O_{\Pr}(1),                   \tag{5}
$$
前两项联合收敛，$\pi_*(B)>0$ 为该胞质量极限。只须用[竖边净流的场分解](flux.md#两层场的正交分解)，因胞内高频的投影也消去 $vu/\eta$。因此所有 $W_l,U_l$ 同为正的概率趋一，在此事件上两数组所定的独立 Poisson 分布总变差趋零。确实它们的亲和度为
$$
     \exp\!\left[-\tfrac12\sum_l(\sqrt{W_l}-\sqrt{U_l})^2\right].
$$
在这个事件上，(2) 左侧所求的分子逐样本至多是 $|e^{W_I}-e^{W_F}|$ 加两倍该总变差乘 $e^{W_I}$。两项由 (3)、(5) 控制。各轴有一个共同符号且两数组符号相同的其余情形，分别反射第二层的整根色轴即可，至多共付 $2^N$ 倍。

剩余情形用 $e^{\sum|W_l|}+e^{\sum|U_l|}$。第一项按 $W$ 的符号分开，若某轴有异号则用 (4)，若每轴同号则反射后由 (5) 控制另一数组符号不符的概率。第二项按 $U$ 的符号分开，异号用 (4)，其余反射后可用 (3) 换回第一份权。零值可分给任意符号。每次使用 (4)、(5) 时胞数固定，使用 (3) 时只付固定的 $2^N$ 倍。这就证明 (2)。

## 条件分布

给出 $\boldsymbol k$ 和两份振幅后，真实图的未归一密度为 $\mathbb E[G_{\boldsymbol k}(W)\mid r,r']$，分胞图则为 $\mathbb E[G_{\boldsymbol k}(U)\mid r,r']$。两者非负，由条件 Ising 矩即知。在分胞图中后者是两个单层矩的乘积再乘确定常数，故两振幅在给出 $\boldsymbol k$ 后恰独立同律。给各型随机排序不改上述比较。(2) 从而给出两份包含 $\mathcal C,r,r'$ 的联合概率在总变差下趋同。将分胞图的 $\mathcal C$ 边缘换成真实图边缘只再付同一误差，得到 (1) 第一行。

对第二行取实 $a$，写 $\widehat a=a-\nu_\mathcal C^F(a)$，其中 $\mathcal C$ 作参数。真实图中，给定整张 $I$ 后两振幅条件独立同律，故所求期望等于
$$
                  \mathbb E_{\mathsf T}
                          \widehat a(\mathcal C,r)\widehat a(\mathcal C,r').
$$
用第一行比较到条件乘积后为零。$\widehat a$ 的统一模界为二，故可取上确界。复值只须取共轭。

(1) 也允许在两层分别加上任意只按该层振幅及 $\mathcal C$ 抽样的独立辅助资料。例如可读完一层的全部振幅后选取一列非负窗，检验在这份振幅确定的**无源**符号图上一条路径的某个事件。这里不能把已经按实际端点插入过的内部符号图当成这份辅助资料。
