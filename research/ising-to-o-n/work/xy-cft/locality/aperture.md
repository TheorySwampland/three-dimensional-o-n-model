# 在切向平移下平均带噪观察空间

**研究推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$。令 $X$ 为时间零整层，$R(X)=E[F\mid X]$ 为[有隙预测](label.md)中的读数，$F$ 单侧、支在直径 $C L$ 的盒中、与整层相距至少 $cL$，$\|F\|_2\le1$。本页不要求柱曲率。给定任意确定实子空间 $E\subset\ell^2(\mathbb Z^2;\mathbb R^2)$，只用直径 $C L$ 的平面片，不限维数。以 $\Pi$ 为正交投影，$\tau_j$ 为切向平移。记
$$
          \Xi_E=\left\|\frac1{|B_L|}\sum_{j\in B_L}
                          \tau_j\Pi\tau_{-j}\right\|_{\rm op},
         \qquad B_L=[-L,L]^2\cap\mathbb Z^2 .
$$
设 $N$ 为独立的标准高斯表。若 $\operatorname{Var}R\ge a>0$，则
$$
   \boxed{\qquad
      \inf_g E|R(X)-g(\Pi(X+\beta_\chi^{-1/2}N))|^2
                           \ge \frac{c_a}{1+L\Xi_E}.
                   \qquad}                                         \tag{1}
$$
这里噪声加在单层上，噪声比给定值更大也适用。两层的[整张高斯缝](gaussian.md)有不同的条件律，(1) 未推到该缝。与[按秩的排除](compression.md)相比，(1) 排除所有平移后很少重叠的观察空间，其秩允许接近面积量级。

## 一份噪声同时做多次观测

设 $g$ 的误差为 $e$，令 $Q(X)=E_N g(\Pi(X+\beta_\chi^{-1/2}N))$。固定 $0<\delta\le1$，取 $B=B_{\lfloor\delta L\rfloor}$，在**同一张** $X,N$ 上取全部平移后的估计平均 $\bar g$，记其噪声均值为 $\bar Q$，$R$ 同样平均得 $\bar R$。由[切向谱锥 (2)](label.md#沿空间平移擦除重复的字母)，
$$
        \|\bar Q-R\|_2\le\sqrt e+C\delta .
$$
每个估计在给定 $X$ 后只用 $\tau_j E$ 内的高斯。由该几何及独立噪声，
$$
           E\operatorname{Var}_N\bar g
                \le C\delta^{-2}\Xi_E\,E\operatorname{Var}_N g
                \le C\delta^{-2}\Xi_E e .                            \tag{2}
$$

确实，固定 $X$，在噪声的 $L^2$ 中以 $P_j$ 表投影到仅用 $\tau_j E$ 且均值为零的函数。第 $m\ge1$ 阶高斯混沌中，这个投影是 $\Pi_j^{\otimes m}$ 在对称张量上的限制，$\Pi_j=\tau_j\Pi\tau_{-j}$。可取以该子空间开头的正交基再用独立一维 Hermite 多项式验证。每项被 $\Pi_j\otimes I^{\otimes(m-1)}$ 上盖，故
$$
          \left\|\fint_{j\in B}P_j\right\|
                      \le\left\|\fint_{j\in B}\Pi_j\right\|
                      \le C\delta^{-2}\Xi_E .
$$
对各自属于 $P_j$ 像的中心化估计 $g_j^\circ$，与任意单位向量 $v$ 配对后用 Cauchy，
$$
      \left|\fint_j\langle g_j^\circ,v\rangle\right|^2
          \le\left(\fint_j\|g_j^\circ\|^2\right)
                                   \left(\fint_j\|P_j v\|^2\right).
$$
再取期望并用平稳性，得到 (2)。

## 从噪声方差回到时间链

用[单层带噪估计控制真实一步](../virial/noise.md#用加噪观测控制相邻层的变化)，可取 $\bar g$ 为 $\bar Q$ 的估计，故
$$
            E|\bar Q(X_0)-\bar Q(X_1)|^2
                       \le 2 E\operatorname{Var}_N\bar g .
$$
一步转移为正压缩，换成 $m$ 步右侧只须乘 $m$。$\bar Q$ 用的片直径仍为 $O(L)$，故 $m=\lceil C_0 L\rceil$、$C_0$ 充分大时，[任意块最大相关](../../continuity/maximal.md#结论)使此 $m$ 步平方差下控 $\operatorname{Var}\bar Q$。从而
$$
             \operatorname{Var}R
                  \le C(\delta^2+e+\delta^{-2}L\Xi_E e) .
$$
按 $a$ 先取充分小的固定 $\delta$ 就得 (1)。

## 两个读法

* 若空间只用 $n$ 个位置，即使允许各点的两色全部读出，$\Xi_E\le n/|B_L|$，只需上盖为坐标投影。式 (1) 给出 $c_a/(1+n/L)$。要达到 $O(1/L)$ 均方误差，所用位置必须占正面积比例。
* 以 $a_i$ 为 $E$ 的任意实正交归一基，Fourier 变换按归一 Haar 使用。把 (2) 中系数空间的正项平移和补到整张平面，用 Parseval 可见
$$
          \Xi_E\le \frac1{|B_L|}
           \sup_p\left\|\sum_i\widehat a_i(p)
                                       \widehat a_i(p)^*\right\| .
$$
故达到 $O(1/L)$ 还要求某一单位实系数表 $a\in E$ 和某一频率 $p$ 满足 $|\widehat a(p)|\ge c' L$。确实先允许复系数，用矩阵算子范数选出单位向量，再取实部或虚部。这里只得到一个频率，未要求它靠近零。

式 (1) 同时适用于若干估计在平均时各用不同的空间。具体只须各自给出同一 $R$ 或其短程平移的均方估计，把 (2) 中的平均投影换成实际所用投影的平均。此时还需所有平移后的支撑装在同一个直径 $O(L)$ 的片中，以便使用最后的最大相关界。
