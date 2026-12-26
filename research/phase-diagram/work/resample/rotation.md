# 用条件两块二点的乘积检验真实变温

研究推导，待复核。取有限零场球面铁磁图，边强 $\beta J_{ij}$，$J_{ij}\ge0$。将 $N=k+l$ 根坐标分成两块，$q_i$ 为第一块平方长度，记其律 $\mu$。$X,Y$ 分别为两块中的一根固定坐标。记
$$
 K_{ij}=\mathbb E[X_i X_j\mid q],\qquad
 H_{ij}=\mathbb E[Y_i Y_j\mid q],\qquad T_{ij}=K_{ij}H_{ij}.
$$
两块条件独立。$T$ 是逐项乘积，不是矩阵乘积。记条件总能量为
$$
        A(q)=\sum_{\{i,j\}} J_{ij}(k K_{ij}+l H_{ij}),\qquad
                    \alpha=\frac N{2kl}.
$$
未加限制的恒等式允许任意 $k,l\ge1$。取 $k,l\le2$ 时，两块均有角矩比较，且 $q$ 满足[格条件](spray.md#半径的最大外界和最小外界)。

## 二阶式

矩阵 $T$ 半正定且各元非负，$T_{ii}=q_i(1-q_i)/(kl)$。对光滑实测试 $f(q)$ 写 $f_i=\partial_i f,\ f_{ij}=\partial_i\partial_j f$。分别有
$$
 \begin{aligned}
   \mu\sum_j T_{ij} f_j
                             &=\alpha\operatorname{Cov}_\mu(q_i,f),\\
   \mu\mathcal L f&=0,\qquad
     \mathcal L f=\sum_{ij}T_{ij} f_{ij}
                         -\alpha\sum_i(q_i-k/N) f_i .                \tag{1}
 \end{aligned}
$$
对固定 $q$ 求 $\beta$ 导数用点号，则有
$$
 \boxed{\quad
    -\operatorname{Cov}_\mu(A,\mathcal L f)
      =\mu\sum_{ij} f_i T_{ij}\partial_j A
      =\mu\sum_{i\ne j}\dot T_{ij} f_{ij}.
        \quad}                                                       \tag{2}
$$
若 $k,l\le2$，则 $\dot T_{ij}\ge0$，因为给定 $q$ 后的两张角图各自随边强单调。故在 $f_{ij}\ge0\ (i\ne j)$ 时，固定读数 $-\mathcal L f$ 在当前温度的真实响应非负。更一般地，在真实律上取两温 $b<b'$ 且 $f$ 的所有异点混合偏导非负，直接有
$$
                \mu_{b'}[-\mathcal L_b f]\ \ge\ 0
                                  =\mu_b[-\mathcal L_b f] .           \tag{3}
$$
只需在第一项再加上 $\mu_{b'}\mathcal L_{b'} f=0$。这里对固定输入函数及其导数有完全的方向，但未证明实际磁化测试可分解成这样的读数。

证明时，$T$ 是给定 $q$ 后向量 $(X_i Y_i)_i$ 的二阶矩。各元非负还用到两个无场图单轴二点非负。沿全图同时转动这两根轴，取 $\delta X_i=Y_i,\ \delta Y_i=-X_i$，对 $X_iY_i f$ 使用不变性，得到
$$
          2\mu\sum_j T_{ij} f_j
              =\mu\left[(q_i/k-(1-q_i)/l)f\right].
$$
第一式也说明 $\mu[g\mathcal L f]=-\mu\sum_{ij} f_i T_{ij} g_j$，只须将测试换成 $g f_i$ 并求和。对 $\mu\mathcal L f=0$ 求真实温度导数，$\mu$ 的对数导数为 $A-\mu A$，$T_{ii}$ 不变，得到 (2)。所有核在闭方盒上光滑，因为积分角度后只含各半径的偶次及严格正的配分分母。证明不须对端点有奇性的振幅密度直接分部。

## 对每条真实边的上下界

以下取 $k,l\le2$，$\beta>0$。设 $f$ 逐点不减，$C_i=\operatorname{Cov}_\mu(f,q_i)$。对每条边 $ij$ 记
$$
    g_{ij}=\mathbb E[s_i\cdot s_j],\qquad
    h_{ij}=\mathbb E\frac{N(s_i\cdot s_j)^2-1}{N-1}.
$$
令
$$
 \begin{aligned}
   a_{ij}&=\operatorname{Cov}_\mu(f,K_{ij})
                       -g_{ij}(C_i+C_j)/(2k),\\
   b_{ij}&=-\operatorname{Cov}_\mu(f,H_{ij})
                       -g_{ij}(C_i+C_j)/(2l).
 \end{aligned}
$$
两者均非负，见[固定一个振幅](../doubling/share.md#一般测试的真实变温)的论证或下文。直接表示其和为
$$
    B_{ij}=\mu\sum_v f_v
      \big[K_{iv} H_{jv}+K_{jv} H_{iv}
                   -g_{ij}(K_{iv} H_{iv}+K_{jv} H_{jv})\big] .
$$
记 $m_d$ 为 $d$ 维单位球面单轴指数矩的对数导数，$x=\beta J_{ij}$。有
$$
 \boxed{\begin{aligned}
  a_{ij}+b_{ij}=B_{ij}
     &\ \ge\,
       \min\left\{\frac{m_k(x)}{2k},\frac{m_l(x)}{2l}\right\}
                  (1-h_{ij})\frac{C_i+C_j}{2},\\
        -lB_{ij}
     &\ \le\ \operatorname{Cov}(f,s_i\cdot s_j)
                =k a_{ij}-l b_{ij}
     \ \le\ kB_{ij}.
 \end{aligned}}                                                      \tag{4}
$$
因此对所有递增测试，给定 $q$ 后不一定有正号的方括号在按全表梯度取权后有定量正号。

先作整图转动，对 $X_iY_j f$ 分部，得
$$
       \operatorname{Cov}_\mu(f,K_{ij}-H_{ij})
                    =2\mu\sum_v f_v K_{iv}H_{jv}.
$$
交换 $i,j$ 后取平均，用 (1) 消去 $C_i,C_j$，即得 $a_{ij}+b_{ij}=B_{ij}$。第二行只须两份残差各非负。

固定 $q_i$ 后，令
$$
           L_{ij}=kK_{ij}/q_i,\qquad P_{ij}=lH_{ij}/(1-q_i).
$$
两个读数的条件均值均为 $g_{ij}$，因为 $\mathbb E[s_j\mid s_i]=g_{ij}s_i$。它们在其它各点分别不减、不增，并且
$$
   \partial_{q_j} L_{ij}\ge m_k(x)/2,\qquad
               -\partial_{q_j} P_{ij}\ge m_l(x)/2 .
$$
事实上 $L_{ij}$ 是 $\sqrt{q_j/q_i}$ 乘第一块单位角点积均值。只微分前因子，再把角点积用单边值 $m_k(x\sqrt{q_i q_j})$ 下界，利用 $m_k(z)/z$ 不增即可。第二块同理。记 $\operatorname{Cov}_i$ 为固定 $q_i$ 的条件协方差，故
$$
 \begin{aligned}
       \operatorname{Cov}_\mu(f,K_{ij})-g_{ij} C_i/k
            &\ge \frac{m_k(x)}{2k}\mu[q_i\operatorname{Cov}_i(f,q_j)],\\
       -\operatorname{Cov}_\mu(f,H_{ij})-g_{ij} C_i/l
            &\ge \frac{m_l(x)}{2l}\mu[(1-q_i)\operatorname{Cov}_i(f,q_j)].
 \end{aligned}                                                       \tag{5}
$$
此外，给定 $s_i$ 后，$s_j$ 的条件二阶矩沿 $s_i$ 及其垂直空间分别是标量，故
$\mathbb E[q_j\mid q_i]=k/N+h_{ij}(q_i-k/N)$。从而
$\mu\operatorname{Cov}_i(f,q_j)=C_j-h_{ij} C_i$。将 (5) 两式相加，再交换 $i,j$ 取平均，得到 (4)。

## 三维三分量

取 $k=1,\ l=2$，三维最近邻偶周期，$D$ 为邻接阵，$g,h$ 为最近邻的 $g_{ij},h_{ij}$。在固定递增测试 $f$ 时，(4) 求和给
$$
 \begin{aligned}
   B&=\mu\sum_v f_v[K(D-6g I)H]_{vv},\\
        -2B&\le\partial_\beta\mu f\le B,\\
      B&\ge m_2(\beta)(1-h)\,\mu\sum_v f_v(K H)_{vv} .
 \end{aligned}                                                       \tag{6}
$$
这里括号内是普通矩阵乘积，最后一行用 $m_2\le m_1$ 及 (1)。若测试本身随温度改变，第二行中间改为 $\partial_\beta\mu f-\mu\dot f$。$B$ 也可看成各边两份剩余协方差的总和，其正号不能决定二者的比例。特别不能据此直接给出真实磁化率的热导数方向。
