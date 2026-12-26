# 各方向分别保留小簇给出多维位移比较

**研究推导，待复核。** 以下是一项概率引理。维数可按原格步数的小幂增长。各投影方向可以使用完全不同的簇，不要求在所有方向同时选出一组向量长度很小的簇。结论用于[单面运动](motion.md)中正则且有界的能量测试，包括真实高斯消边预测。

## 设定与结论

令 $L\to\infty$，$d\le L^\zeta$。给定某份资料 $\mathcal A$，有
$$
       T=B+\sum_j \sigma_j a_j\in\mathbb R^d,\qquad
                           \Pr(\sigma_j=1\mid\mathcal A)=1/2 ,
$$
其中各 $\sigma_j$ 条件独立且取 $\pm1$，$B,a_j$ 已知。另有任一 $\mathcal A$ 可测的 $W$。设任一部分和在所有符号取值下长度至多 $C L^C$。假定有 $0<\delta\le1$，对每一确定单位向量 $\xi$，
$$
       \Pr\left\{\sum_{j:\,|\xi\cdot a_j|\le L^{-\delta}}
                                  |\xi\cdot a_j|^2<L^\delta\right\}
                                \le C\exp(-c L^\delta).              \tag{1}
$$
取 $\zeta<\delta/100$。若 $F(x,w)\ge0$ 有界，对 $x$ 光滑，任一固定阶的各单位方向导数一致有界，常数与 $L,d,w$ 无关，则对每一固定 $D>0$，
$$
 \boxed{\quad
       E F(T+z,W)\le C_D E F(T,W)+ C_D L^{-D}
                          \qquad (|z|\le L^{\delta/8}) .
       \quad}                                                       \tag{2}
$$
只用有限阶导数，阶数可依赖 $\delta,D$。例如 $F=|\nabla_x h|^2$，其中 $h(x,w)=E_N f(x+N,w)$，$N$ 为独立的标准 $d$ 维高斯，$0\le f\le1$ 任意可测，则具有这些界。事实上高斯平移的 $j$ 阶导数张量的 Hilbert–Schmidt 范数至多 $\sqrt{j!}$，只需在 $N$ 的 Hermite 正交展开中保留总阶数 $j$ 的投影。

## 分组与频率

独立地将每项等概率放到 $J$ 批之一，$J$ 是稍后选的固定整数。再给出批次。记各批符号和的条件律为 $\rho_i$。给定 $\mathcal A$ 先对批次平均，
$$
          E_{\rm batch}|\widehat\rho_i(t)|
                =\prod_j\big(1-J^{-1}+J^{-1}|\cos(t\cdot a_j)|\big).
$$
先固定 $t$，在 (1) 中用 $\xi=t/|t|$。当 $L^{-\delta/4}\le |t|\le L^\delta$，保留该方向的小项，它们都满足 $|t\cdot a_j|\le1$。故
$$
              E|\widehat\rho_i(t)|\le C_J e^{-c_J L^{\delta/2}} .
$$
置 $\sigma=L^{-\delta/2}$，在每一批内附加协方差 $\sigma^2 I_d/J$ 的高斯，条件密度记为 $p_i$。对 $R=L^{-\delta/4}$，有
$$
                E\int_{|t|>R}|\widehat p_i(t)|\,dt
                                    \le e^{-c'_J L^{\delta/2}} .     \tag{3}
$$
低端至 $L^\delta$ 的积分体积至多 $\exp(Cd\log L)$，高端用高斯因子，先取一半作为 $e^{-L^\delta/(4J)}$，另一半仍有同等体积上界。由 Markov，除去至多 $C_J e^{-c''_J L^{\delta/2}}$ 的资料概率，所有批次在给定后的高频绝对积分仍至多为 $e^{-c''_J L^{\delta/2}}$。

在这些资料上，对各批及任意向量 $|z|\le2 L^{\delta/8}$，
$$
                     \|p_i(\cdot+z)-p_i\|_1
                                   \le C_J L^{-\delta/8}.           \tag{4}
$$
为避免维数指数费用，只沿 $e=z/|z|$ 作一维卷积。取一维 Schwartz 核的 Fourier 变换在 $[-1,1]$ 为一、支于 $[-2,2]$，将实空间核伸缩为 $R q(Ru)$。将 $p_i(x)$ 替换成 $\int R q(Ru) p_i(x-ue)\,du$ 时，上确界误差由 (3) 的资料上界乘常数控制。卷积后沿 $z$ 平移的 $L^1$ 变化至多 $|z|R\|q'\|_1$。上确界误差只在足够大固定幂的 $L$ 球上积分，费用 $e^{O(d\log L)}$ 可吸收。球外直接对原密度及其平移用符号和的长度界与高斯尾。这证明 (4)。

## 只移动有足够密度的一批

在给定上述资料后取独立的 $Z_i\sim p_i$。若 $p_i(Z_i)>2p_i(Z_i+z)$，称该批对 $z$ 不可用。由 (4)，概率至多 $C'_J L^{-\delta/8}$。所有批均不可用的概率至多 $(C'_J L^{-\delta/8})^J$。若第 $i$ 批可用，将 $Z_i$ 换元到 $Z_i+z$，其余批不动，该项积分最多为未移动的两倍。逐批求和并取 $J>8(D+1)/\delta$，对 $\|F\|_\infty\le C$ 便有
$$
          f(z)= E F(T+\sigma N+z,W)
                    \le 2J f(0)+ C_D L^{-D},
                             \qquad |z|\le 2 L^{\delta/8}.           \tag{5}
$$
这里已经把批次及资料平均，极少量的坏资料只用上确界控制。各批的总和连同 $B$ 恰有 $T+\sigma N$ 的条件律。此步允许任意非负有界可测 $F$。

## 撤去高斯平滑

置 $g(z)=E F(T+z,W)$。一般不能从 (5) 逐点去掉噪声。现在用所设的测试正则性。对每一固定整数 $h\ge2$，沿热半群的参数在 $\sigma^2/2$ 处反向作实 Taylor 展开，得
$$
           g(z)=\sum_{i=0}^{h-1}
                       \frac{(-\sigma^2/2)^i}{i!}\Delta^i f(z)
                       +O_h((d\sigma^2)^h).                         \tag{6}
$$
余项中只需控制 $g$ 的 $2h$ 阶混合导数，一切固定阶混合界由极化得到。

对 $1\le i<h$，在 $|z|\le L^{\delta/8}$ 处，以步长 $\sqrt\sigma$ 和固定高阶差分估计 $\Delta^i f$。各混合导数只涉及至多 $2i$ 个坐标。在这些坐标上逐一用一维多项式插值，固定阶数 $P>2h$，可选系数对总次数不超过 $P-1$ 的 Taylor 多项式给出准确导数。节点均在 $z$ 的 $C_{h,P}\sqrt\sigma$ 邻域，系数绝对和至多 $C_{h,P}\sigma^{-i}$。故由 (5)，
$$
        \sigma^{2i}|\Delta^i f(z)|
          \le C_{h,P,D}(d\sigma)^i
                            \big(f(0)+L^{-D}+\sigma^{P/2}\big).
$$
先选 $h,P$ 足够大使 (6) 的余项和 $\sigma^{P/2}$ 至多 $O(L^{-D})$。因 $d\sigma=o(1)$，得到
$$
                 |g(z)-f(z)|\le o(1) f(0)+C_D L^{-D}.
$$
先在零点用此式控制 $f(0)$，再用 (5) 和一般 $z$ 的同式，即得 (2)。
