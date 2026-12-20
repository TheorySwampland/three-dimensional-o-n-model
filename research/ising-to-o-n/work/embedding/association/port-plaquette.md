# 球谐边代价的方片修正

在[任意平移态的球谐边代价](port-unitary.md)中，取各向同性的 $\beta>0$，$d\ge2$，$N\ge2$。仍允许实连续的平移不变单点势、任意平移不变 Gibbs 态或有限偶周期 Gibbs 律。用 $d_l$ 表示 $l$ 次球谐空间的维数，$\Pi_l$ 为其投影，$t_l$ 为核 $T(s,t)=e^{\beta s\cdot t}$ 的相应特征值。记
$$
     J_l(s\cdot t)=\Pi_l(s,t)/d_l,\qquad q_l=t_l/t_0,
            \qquad r=q_1=r_N(\beta).
$$
以下 $J_l$ 专指归一化球谐核，特别 $J_1(x)=x$。对边 $e=xy$，记
$$
        p_l=t_l\,\mu\left[\Pi_l(s_x,s_y)/T(s_x,s_y)\right].
$$
这是[边的次数分布](port-unitary.md#逐个球谐次数的比较)。以下为研究推导，待独立复核。

## 结论

对任一最近邻边、每个 $l\ge1$，有
$$
 \boxed{\quad p_l\ge k\,d_l q_l^4\,p_0^{\,2^k},
                        \qquad 1\le k\le d-1 .\quad}                    \tag{1}
$$
特别令 $D_l=1/r_{N+2l}(\beta)-r_{N+2l}(\beta)$，
$\alpha_l=(N+2l-1)/(N-1)$，$B=\sum_{l\ge1}d_l q_l^4\ge N r^4$。在[红外二点界](port-unitary.md#局部代价)中，可将点积核的系数 $D_0$ 换成
$$
        D_0-(D_0-D_1/\alpha_1)\,
                \max_{1\le k\le d-1} \frac{k B}{1+2^k k B} .             \tag{2}
$$
这是与体积和所选平移不变态无关的严格改进。确实 $D_0>D_1/\alpha_1$。对 (1) 求和，令 $u=1-p_0$，则
$u\ge k B(1-u)^{2^k}\ge kB(1-2^k u)$。再用[局部代价 (4) 后的估计](port-unitary.md#逐个球谐次数的比较)即得 (2)。

## 单边中的两个球谐

先只取两个由一条边耦合的单位自旋，记此概率为 $\rho$。对任意 $l,m\ge0$，
$$
     \rho(J_l J_m)\ge q_l q_m=\rho(J_l)\rho(J_m).                       \tag{3}
$$
令 $\lambda_l=l(l+N-2)$。在 $\lambda_l$ 上取值 $\log q_l$ 并作分段线性插值，所得函数 $F$ 凸且 $F(0)=0$。事实上相邻斜率为
$$
                  \frac{\log r_{N+2l}(\beta)}{N+2l-1},
$$
由[相邻维数比较 (5)](port-tree-weak.md#边的两个转移系数)可知斜率递增。

写 $J_l J_m=\sum_j a_j J_j$。各 $a_j\ge0$，因为两正定核的逐点乘积仍为正定核，在每次球谐的特征值非负。此和有限，因为左边是多项式。在 $1$ 处取值和求导，得
$$
        \sum_j a_j=1,\qquad
        \sum_j a_j\lambda_j=\lambda_l+\lambda_m.
$$
此处 $J_j'(1)=\lambda_j/(N-1)$，由球面 Laplace 方程
$(1-x^2)J_j''-(N-1)xJ_j'=-\lambda_j J_j$ 即得。由凸性，$F(a+b)\ge F(a)+F(b)$ 对非负 $a,b$ 成立。因此
$$
    \rho(J_lJ_m)=\sum_j a_j q_j
       \ge\exp F(\lambda_l+\lambda_m)\ge q_l q_m,
$$
证得 (3)。

## 删边反射正性的使用

若某一概率 $\nu$ 满足
$$
        t_m\,\nu\left[\Pi_m(s_x,s_y)/T(s_x,s_y)\right]\ge0
                 \quad(m\ge0),
$$
则 $\nu[J_l(s_x\cdot s_y)]\ge q_l$。确实以 $u_m$ 记以上非负数，它们的和为一。展开核 $T J_l$ 得
$$
         \nu(J_l)=\sum_m u_m\,\frac{\rho(J_lJ_m)}{q_m},
$$
再用 (3)。该展开绝对一致收敛，因为 $T J_l$ 是固定次数多项式乘具有阶乘衰减的球谐级数，且 $|J_j|\le1$。

下文使用以下局部形式。在坐标半整面上任取有限组切边，原期望除以这些边的 $T$ 因子后，对相邻两层的任意实连续柱函数仍给反射正的双线性型。对周期图以对应的双镜面应用即可，因为未删除的切边核均正定。无限图见[删去切边后的相邻层比较 (2)](../../continuity/plane.md#半整面的两种扰动)，取足够大的层块并把无需删除的核乘回。

## 单位立方块上的联合次数

在垂直于所考察边的横截面中选 $k$ 个坐标方向，取这些方向上格距为一的 $k$ 维立方块的 $2^k$ 个角点。用 $\mathcal A$ 记从这些点向相邻层连接的平行边集，使目标边 $e$ 在其中。各边 $a=xx'$ 都从同一层指向另一层。记
$$
     W_{\mathcal A}=\prod_{a=xx'\in\mathcal A} \frac{t_0}{T(s_x,s_{x'})},
        \qquad
     \nu(H)=\frac{\mu(W_{\mathcal A} H)}{\mu(W_{\mathcal A})}.
$$
由刚才的删边反射正性，对每组次数 $l_a\ge0$，
$$
   \mu\left[\prod_{a=xx'\in\mathcal A}
                  \frac{t_{l_a}\Pi_{l_a}(s_x,s_{x'})}{T(s_x,s_{x'})}
        \right]\ge0.                                                    \tag{4}
$$
事实上把各投影核在实正交规范基上展开，分子逐项为反射两侧的同一测试乘积。对次数求和即得总和一，边 $e$ 上的边缘正是 $p_l$，全零事件的概率是 $\mu(W_{\mathcal A})$。沿这 $k$ 个横向坐标逐一用反射正性和 Cauchy–Schwarz，得
$$
                    \mu(W_{\mathcal A})\ge p_0^{2^k}.                    \tag{5}
$$
每一步将一个低一维的块与其镜像相乘，均值至少为原均值的平方。初始单边的均值即 $p_0$。

固定 $e=xx'$ 的一个立方块内邻边 $a=yy'$，即 $x,y$ 横向相邻。因删除集 $\mathcal A$ 关于横跨 $xy$ 的半整面镜像对称，$\nu$ 满足上一节给出的球谐非负条件，边取 $xy$。具体地，先在这张横向镜面上删除 $xy$，再把 $W_{\mathcal A}$ 写成镜像的一对层函数乘积，乘入反射正的测试即可。故
$$
                         \nu(J_l(s_x\cdot s_y))\ge q_l.                 \tag{6}
$$

令 $Y_1,\ldots,Y_{d_l}$ 为 $l$ 次球谐的实正交规范基。对原来垂直于边 $e$ 的镜面，$\nu$ 的反射正性给出
$$
 \begin{aligned}
  \nu[\Pi_l(s_x,s_{x'})\Pi_l(s_y,s_{y'})]
    &\ge\sum_{a,b=1}^{d_l}\nu[Y_a(s_x)Y_b(s_y)]^2\\
    &\ge \frac1{d_l}\nu[\Pi_l(s_x,s_y)]^2
     \ge d_l q_l^2 .
 \end{aligned}
$$
第一步在每一项与常数函数之间用 Cauchy–Schwarz，第二步只取矩阵对角。于是在 (4) 中只指定这两条边的次数等于 $l$，其余全为零，得到的概率至少为
$d_l q_l^4\mu(W_{\mathcal A})$。边 $e$ 有 $k$ 个这样的相邻边可选。当 $l\ge1$ 时这些事件互斥，相加并用 (5) 就是 (1)。
