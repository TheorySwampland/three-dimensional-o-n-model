# 用第三根轴补偿前后两段的行列式

研究推导，待复核。沿用[开迹和闭迹的两份按时间取根律](depletion.md#两种按时间取根的律)。三维最近邻，$N\ge3$ 固定，$\beta$ 为固定有序点。根取在 $i$。记取根时刻前后两段为 $-,+$，两段在位置 $j$ 的停留时间为 $s^\pm_j$，在无向边 $e$ 的实际通过次数为 $n_e^\pm$，反复通过按次数计。

## 任意点数的统一比较

两份律在任意固定数目的这些读数上的联合分布之差弱趋于零，位置允许随周期移动。更具体地，取 $\lambda^\pm_j\ge0$，$0\le w^\pm_e\le1$，置
$$
 \begin{aligned}
     T&=\prod_{\epsilon\in\{-,+\}}\left(
         e^{-\sum_j\lambda^\epsilon_j s^\epsilon_j}
                    \prod_e(w^\epsilon_e)^{n^\epsilon_e}\right),\\
     c&=\sum_{\epsilon\in\{-,+\}}\left(
           \sum_j\lambda^\epsilon_j+
                  \beta\sum_e(1-w^\epsilon_e)\right).
 \end{aligned}
$$
令 $X,Y,Z$ 为三根两两正交的单位坐标，横线表示整盒均值。写 $m=m_*(\beta)>0$，$A$ 为沿 $X$ 选向的纯态下 $X_0^2-Y_0^2$ 的期望。则
$$
 \boxed{\quad
    \left|\widehat{\mathbb E}_1[T\mid i]
             -\widehat{\mathbb E}_2[T\mid i]\right|
      \le C_{\beta,N}\, e^{2c}
               \left\langle\left|\bar X\bar Y-
                                  \frac{m^2}{A}\overline{XY}\right|
                         \right\rangle .
         \quad}                                                      \tag{1}
$$
对充分大周期成立。右边的绝对值期望趋于零，故比较对总量 $c$ 有界的全图测试也一致。这里用的只是[平移不变的周期极限与整盒经验态](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)。特别地，任意共同子列的两个联合弱极限必相同。与[不超过 $N-1$ 处的局部表示](determinant.md)相比，这里没有点数限制，但未单独证明任意固定窗的全列收敛。

## 正的补偿测度

在任一有限图上，以 $J$ 记原来的实际键强，取 $B_{jk}=w_{jk}J_{jk}$，$\Lambda=\operatorname{diag}(\lambda)$。令
$$
    M=\operatorname{diag} z-J/2,\qquad
     M'=M+E,\qquad E=\Lambda+(J-B)/2 .
$$
$z$ 各分量充分大。存在正测度 $\sigma$ 在非负正交象限，Laplace 变换为
$$
   \mathcal L\sigma(z)=\left(\frac{\det M'}{\det M}\right)^{1/2}.
                                                                    \tag{2}
$$
事实上取对数得
$$
     \frac12\int_0^1\operatorname{Tr}\big[E(M+tE)^{-1}\big]\,dt .
$$
$E$ 各项非负，而逆阵的各项均有非负的游走级数，每步耦合为 $(1-t)J+tB$，每处对角因子 $(z_j+t\lambda_j)^{-1}$ 是带指数衰减的时间积分。因此上式是正测度的 Laplace 变换。取卷积指数即得 (2)。在充分大的 $z$ 处级数收敛，所以所得测度局部有限。

对平方半径 $r$ 的图，以下 $X,Y,Z$ 均乘相应 $\sqrt r$。置
$$
   V(W)=\sum_j\lambda_j W_j^2+
                     \sum_{\{j,k\}}(J-B)_{jk} W_j W_k ,
        \qquad
   U(F)(r)=Z_{\rm part}(r)\prod_j\frac{r_j^{\alpha-1}}{\Gamma(\alpha)}
                                    \langle F\rangle_r ,
$$
其中 $\alpha=N/2$，$Z_{\rm part}(r)$ 是原键配分，$U=U(1)$ 指无测试的函数。卷积时在正交象限外延零。对只读物理 $X,Y$ 两张表的任意有界连续测试 $F$，有
$$
              \boxed{\qquad \sigma*U(e^{-V(Z)}F)=U(F).\qquad}       \tag{3}
$$
确实取关于全部 $r_j$ 的 Laplace 变换，各轴相互独立，未归一权为 $\det(M)^{-\alpha}$，每轴的协方差为 $M^{-1}/2$。第三轴乘上 $e^{-V(Z)}$ 后只引入 $(\det M/\det M')^{1/2}$，正好被 (2) 补偿。各量在充分大的实 $z$ 处绝对可积。由于 $\alpha>1$，$U$ 含先验幂时在坐标边界连续延零，局部有限的卷积亦连续。故等式在每个正的 $r$ 上成立。

记 $c'=\sum_j\lambda_j+\sum_e(J_e-B_e)$。若 $0\le r_j\le1$，则 $|V(Z)|\le c'$，因而对 $F\ge0$ 有
$$
                    \sigma*U(F)\le e^{c'}U(F).                      \tag{4}
$$
此式允许先后应用多次。每次用同一根第三轴即可，因为右侧仍只在 $U$ 内测试 $X,Y$ 两轴。

## 切开实际配对路

以 $\sigma_\pm,V_\pm,M'_\pm$ 记前后两组参数构造的对象。在原图单位半径处有
$$
 \begin{aligned}
 &G_{uv}\mathbb E_{uv}\int_0^\ell
                       \mathbf1_{\eta_t=i}T\,dt\\
 &\qquad=\frac{4\alpha}{U(\mathbf1)}
        \left[\sigma_-*\sigma_+*
          U\left(e^{-V_-(X)-V_+(Y)}X_u X_i Y_i Y_v\right)\right]\!(\mathbf1).
 \end{aligned}                                                       \tag{5}
$$
为验证它，恢复一般平方半径，左边补上 $\sqrt{r_u r_v}$，两边乘 $U(r)$。由[时间密度的变换 (3)](../inequality/erase.md#主子式的变换)，左边沿实际取根时刻切开后，变换为
$$
    \alpha\det(M)^{-\alpha}
            [(M'_-)^{-1}]_{ui}[(M'_+)^{-1}]_{iv}.
$$
这是因为两段在给定步列和时间后各自乘 $T$ 中的一组权，余图未变。右边在 $X,Y$ 两轴分别改精度阵，两个协方差各给二分之一，改配分的因子分别由两个 $\sigma$ 消去，得到相同变换。左边的连续性也可按固定步列先缩放各点停留时间的单纯形，再用无倾斜级数在紧集上一致收敛。

对两份端点权分别求未归一平均，(5) 的 $X_uY_v$ 依次替换成 $\bar X\bar Y$ 与 $\overline{XY}$。将第一式减去第二式的 $m^2/A$ 倍，取绝对值。先用
$|X_iY_i|\le1$ 和 $|V_-(X)+V_+(Y)|\le c$，再对
$$
                      F=\left|\bar X\bar Y-\frac{m^2}A\overline{XY}\right|
$$
两次用 (4)，得到上界 $4\alpha e^{2c}\langle F\rangle$。无倾斜时的两份质量为
$4\alpha\langle X_iY_i\bar X\bar Y\rangle$ 和 $4\alpha\langle X_iY_i\overline{XY}\rangle$。由整盒经验态的极限，两者都一致离零，且 $\langle F\rangle\to0$。用 $0\le T\le1$ 比较归一化，即得 (1)。

最后，有限个位置的时间位于 $[0,1]$。每条边的通过数至多为相邻点访问数的两倍，按时间取根的两种律下有一致指数尾。确实，原桥的[局部访问尾 (4)](../resample/circulation.md#反复访问的一致局部尾)在两种端点平均下都成立，而根时间 $s_i\le1$，其均值分别为 $n_1/(bV),n_2/(bV)$，由[开闭两路的密度 (5)](depletion.md#两种按时间取根的律)一致离零。所以任意这些局部变量的联合分布紧。由 (1) 的混合 Laplace 变换可辨认所有共同子列的极限，两律之差弱趋于零。

尚缺少把这种比较用于全局热代价 $C_i(\rho)$ 的估计。每处都付出固定衰减的测试使 $c$ 成体积阶，(1) 不直接控制它。即使只处理一个局部测试，(1) 中的整盒绝对误差也未达到体积倒数的精度。
