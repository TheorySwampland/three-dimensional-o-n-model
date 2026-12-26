# 有低频背景时消去一枚孤立高频磁窗

**研究推导，待复核。** 取[同轴磁矩](word.md)的磁场，二点无接触、纯幂 $1/2<\Delta<3/2$，无需柱曲率。给定 $m\ge1$ 枚带中心的实磁窗，$i=1,\ldots,m$，
$$
 \begin{aligned}
       &r_i\le r,\qquad
         |u_i(x)|\le C_M r_i^{\Delta-3}
                                  (1+|x-x_i|/r_i)^{-M}
                      \quad\text{对任意 } M,\\
       &\operatorname{supp}\widehat u_i
                          \subset\{c/r_i\le|k|\le C/r_i\}.
 \end{aligned}
$$
另有 $l\ge0$ 枚任意有号窗 $g_i\in\mathcal H$，其 Fourier 支撑均在 $|k|\le b/r$，其中 $b>0$ 只需依赖 $c,C,m,l$ 取得充分小。若第一窗距其余带中心的窗至少 $D r$，即 $|x_1-x_i|\ge D r$ 对 $2\le i\le m$ 成立，则
$$
       \boxed{\quad
        \left|E\prod_{i=1}^m\Phi(u_i)
                          \prod_{j=1}^l\Phi(g_j)\right|
               \le C_{m,l,N}(1+D)^{-N}\prod_{j=1}^l\|g_j\|_{\mathcal H}
                      \quad(N\ge1).
                   \quad}                                           \tag{1}
$$
同一估计适用于全表的联合累积量，因为在每一分拆中对含第一窗的块用 (1)，其余块用普通矩界。$m=1$ 时由总动量知左端为零。这里**不要求低频背景离开第一窗的邻域**，也没有把低频窗取绝对值。

## 一根切向轴

只须考虑 $D$ 充分大，所有 $\|g_i\|_{\mathcal H}\le1$。先将首窗按频率方向平滑切为固定有限个窄锥及其相反锥，取其中一份，仍有同一形式的快速衰减，由尺度 $r_1$ 的 Schwartz 核卷积即可。令锥中心方向为 $v$。可取时间单位向量 $n$ 使
$$
       |n\cdot v|\le 3/4,\qquad
         |n\cdot(x_i-x_1)|\ge c_m D r\quad (2\le i\le m).
$$
确实第一条件给定正面积，其余只须避开有限个充分窄的带。以 $a$ 为 $v$ 在 $n^\perp$ 上投影的单位方向。当锥足够窄时，
$$
             c'/r_1\le |a\cdot k|\le C/r_1
                              \quad(k\in\operatorname{supp}\widehat u_1).
$$
取 $\eta$ 为一维 Schwartz 函数，$\widehat\eta$ 在 $c'\le |k|\le C$ 取一、在 $|k|\le c'/2$ 取零。写 $\eta_\rho(h)=\rho^{-1}\eta(h/\rho)$。若 $\tau_h$ 表沿 $a$ 平移 $h$ 的推前，则
$$
                          u_1=\int \eta_{r_1}(h)\,\tau_h u_1\,dh .    \tag{2}
$$

## 同时剪切，先把背景拉回

置 $d=c_m D r/10$，将所有带中心的窗各截至其中心半径 $d$，用 $w_i$ 表截后结果。取光滑截断。由[单窗尾部及固定阶矩](packet.md)，将 (2) 代回 (1) 后可在积分内把 $u_i$ 全部换成 $w_i$，误差为 $O_N(D^{-N})$，因为普通磁矩可用 Hölder，且首窗的尾部误差不随平移而变。

取光滑 $0\le\lambda\le1$，在 $|t-n\cdot x_1|\le d$ 上为一，在该距离大于 $2d$ 时为零，$|\lambda'|\le C/d$。令
$$
           \Psi_h(x)=x+h\lambda(n\cdot x)a,\qquad
                     g_{j,h}(x)=g_j(\Psi_h(x)).
$$
这是对所有实 $h$ 定义的剪切，逆为 $\Psi_{-h}$，行列式恒为一。第一窗的推前恰为平移，其余带中心的窗不动。背景先作上述拉回，则 $(\Psi_h)_*g_{j,h}=g_j$。于是被积的矩恰为
$$
            L_h(g_{1,h},\ldots,g_{l,h}),
$$
其中 $L_z$ 表 $w_1,\ldots,w_m$ 和给定的 $l$ 个窗全部沿 $\Psi_z$ 推前后取矩。

由[同轴共同变形 (1)](word.md)，$L_z$ 在 $|z|<c_{m,l}d$ 内为一致有界的多线性型，并逐个输入全纯。另由[双 Lipschitz 变形的二点范数](covariant.md#实变形的二点范数)，有
$$
                \|g_{j,h}\|_{\mathcal H}\le C(1+|h|/d)^{C'} .
$$
这里双 Lipschitz 常数至多 $1+C|h|/d$，正阶差分范数公式直接给多项式依赖。因此可在 $|h|<c_{m,l}d/2$ 将 $L_h$ 沿参数展开至 $N-1$ 阶，但**不对输入 $g_{j,h}$ 展开**。Taylor 余项在 (2) 中的积分不超过 $C_{m,l,N}(r_1/d)^N$。范围外的真被积项用原来只有首窗平移的表达及普通矩界；将 Taylor 多项式延伸至范围外的费用也由上述多项式增长控制。两者按 $\eta_{r_1}$ 的快速衰减，误差仍为 $O_N(D^{-N})$。

## 有限阶项精确为零

只需说明，对每个 $k<N$，
$$
       \int \eta_{r_1}(h)\,h^k L_0^{(k)}
                          (g_{1,h},\ldots,g_{l,h})\,dh=0.             \tag{3}
$$
对任一连续线性泛函 $T$，$T(g_{j,h})$ 作为 $h$ 的温和分布，其频率支在 $[-b/r,b/r]$。先以 Schwartz 测试对空间积分即见此事。事实上 $\widehat g_j$ 由频率紧支及二点范数可积，代入 Fourier 逆变换，$h$ 上的频率为 $\lambda(n\cdot x)(a\cdot k)$。再按对偶范数逼近，利用已得的多项式增长。故当 $L_0^{(k)}$ 为若干坐标泛函乘积之和时，(3) 中除 $\eta_{r_1}$ 外的部分在 $h$ 上的频率支在 $[-lb/r,lb/r]$，因乘积对应紧支分布卷积，乘 $h^k$ 不扩大支撑。取 $lb<c'/2$ 即得 (3)。一般情形把每个输入先作有限秩正交投影，令投影强趋于恒等，多项式增长及 $\eta$ 的衰减允许支配收敛。故 (3) 对已得的所有有界多线性型成立，即证 (1)。
