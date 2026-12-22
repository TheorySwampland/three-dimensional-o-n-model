# 牛顿核要求二次各向异性压强在自然尺度上发散

**研究推导，待复核。** 采用[纵场的混合矩 (3)](../longitudinal/variance.md#只需单个颜色平面上的连通式)的零场周期端点态、W、可积二荷纪录及共同子列。即 $N\ge3$ 固定，$m_R=R^3 b_R$，$b_R^2$ 为轴上距离 $R$ 的二荷二点，$X_n(f)$ 用普通二点 $g_R$ 定标。这里取 $G(x)=|x|^{-1}$。更一般地，只要该页的固定纵场公式和磁窗高斯极限成立，且 $G$ 的正卷积算子在 $L^2(\mathbb R^3)$ 上无界，即可沿用证明。

对非零实对称无迹矩阵 $T$，定义齐次二次扰动压强
$$
 P_T(u)=\lim_{L\to\infty} L^{-3}\log
  \left\langle \exp\!\left(u\sum_{i\in\Lambda_L}s_i^{\mathsf T}T s_i\right)
  \right\rangle_{\Lambda_L,0}.
$$
取偶周期立方体，未扰动温度固定在 $\beta_*$。极限存在，因固定边长小盒拼接时两份对数配分的损失都只按截边数收费。$P_T$ 凸，$P_T(0)=0$，$P_T(u)\ge0$。

## 任意方向、任意正强度

对每个固定 $\lambda>0$，
$$
 \boxed{\qquad
      R^3 P_T(\lambda/m_R)\longrightarrow+\infty,\qquad
      b_R^{-1}P'_{T,-}(\lambda/m_R)\longrightarrow+\infty .
        \qquad}                                                       \tag{1}
$$
第二式由割线直接得。负向改用 $-T$，故包括只压低任意一个分量或只抬高任意一个分量。这是热力学压强结论，不对同一列边长 $R$ 的周期盒提出假设。

取 $T$ 的正特征值对应的单位特征向量 $n$，特征值 $\tau>0$。令 $Q$ 为边长 $A$ 的固定立方体，$Q_R=RQ\cap\mathbb Z^3$ 取整成整格立方体。热力学极限的局部 Jensen 下界与棋盘上界给
$$
 \lambda \langle D_T(1_Q)\rangle_t
       -\big(t\langle X_n(f)\rangle_t-\log\langle e^{tX_n(f)}\rangle\big)
   \ \le\ \log\left\langle e^{\lambda D_T(1_Q)}\right\rangle
   \ \le\ |Q_R| P_T(\lambda/m_R).
$$
这里 $D_T(1_Q)=m_R^{-1}\sum_{i\in Q_R}s_i^{\mathsf T}T s_i$，$\langle\cdot\rangle_t$ 是乘 $e^{tX_n(f)}$ 的磁倾斜。第二个不等式可取大环面每向 $2^k$ 个小盒，把唯一非空盒沿接面反射复制，每次 Cauchy 的另一半为空，读数为一。重复到填满后取 $k\to\infty$，零场局部极限由[固定温度选态](../../continuity/endpoint.md#周期盒的穿越)可得。赋权盒无朝向变化。

令 $R\to\infty$，左侧趋于
$$
        \tfrac12t^2\left(\lambda\alpha\tau\int_Q (G*f)^2
                                         -(f,f)_G\right) .
$$
指示窗用该页二荷小窗界及 Hölder 逼近。固定非零非负光滑紧支 $f_0$，取 $Q=A Q_0$，$f(x)=A^{-5/2} f_0(x/A)$。第二项不变，第一项长为 $A^2$ 倍。故可先固定 $A$ 使括号为正，再令 $t\to\infty$。这给出 (1)，只用固定 $t$ 的一阶张量读数，无需张量指数的一致可积性。

在所述卷积算子推广中，先在有界盒中找使压缩的正算子范数任意大的盒。取该盒内非负光滑窗使 $(f,f)_G/\|f\|_2^2$ 充分大，Cauchy 给 $\int_Q (G*f)^2/(f,f)_G\ge (f,f)_G/\|f\|_2^2$，同理可得结论。

## 一条混色响应

设 $X=s^1,\ Y=s^2$ 为未定标坐标，$T=e_1e_1^{\mathsf T}-I/N$ 或 $I/N-e_2e_2^{\mathsf T}$。在加了全格 $uT$ 的有限周期图上同时转动所有 $X,Y$，对 $X_0Y_0$ 求导，得到
$$
 \langle X_0^2-Y_0^2\rangle_{u,L}
       =2u\sum_{j\in\Lambda_L}
                   \langle X_0Y_0 X_jY_j\rangle_{u,L}
       =\frac N{N-1} P'_{T,L}(u)
$$
其中末项用未劈开的颜色仍然对称，$P_{T,L}$ 是有限体积压强。由凸收敛，取 $u=\lambda/m_R$ 得
$$
    \lim_{R\to\infty}\liminf_{L\to\infty}
       \frac{1}{R^3 b_R^2}\sum_{j\in\Lambda_L}
                   \langle X_0Y_0 X_jY_j\rangle_{u,L}=+\infty .       \tag{2}
$$
零场同一分母只按半径 $R$ 的盒和计。有限体积微分避免了扰动态的选态或尾项交换。若能对一次此类扰动给出 (2) 左边的有界子列，便可排除对应的 W 牛顿平台。单靠零场两点的估计还没有这种上界。
