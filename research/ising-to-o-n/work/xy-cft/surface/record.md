# 无全格距假设的真二荷逼近与中间半径的平方和

**定理，研究推导待复核。** 三维零场自由 XY，$\beta_\chi$。沿用[真中介](relay.md)的合格半径，取固定的参数使合格集 $\mathcal R$ 有正下对数密度。这样的参数由[真二荷和](../endpoint/power.md)给出。仍以 $o=0,\ y=R e_1,\ P=2o$，$F(P,Q)=C(P-Q)$，$b_R^2=K(y)$，$d_r=b_r/a_r$。记
$$
              m(r,R)=\#\{s\in\mathcal R:r<s<R\}.
$$
所有半径均为二进。只在列出的半径要求增长条件。不假设有任何共形磁子列。

## 原格结论

取 $r\in\mathcal R$ 及一张实权表 $\pi$，支在 $T=u+v$ 上，满足
$$
           |u|,|v|,|u-v|\asymp r,\qquad
                        |\pi(T)|\le C_0 r^{-6}.
$$
令
$$
                  Z_{r,\pi}=d_r\sum_T\pi(T)\, z^T .
$$
则有只依赖 $r,\pi$ 的系数
$$
     \lambda_{r,\pi}
             =\lim_{\substack{R\in\mathcal R\\R\to\infty}}
                 \frac{\langle Z_{r,\pi}\bar z_y^{\,2}\rangle}{b_R^2}.
$$
系数一致有界。若 $\pi$ 为两座固定比例互离小盒中的均匀概率的积，两盒均与原点有固定比例间隙，则 $\lambda_{r,\pi}\asymp1$。每个合格 $R\gg r$ 上，对过 $R e_1/2$ 的坐标面反射，
$$
        \boxed{\qquad
        \frac{\|Z_{r,\pi}-\lambda_{r,\pi} z_o^2\|_{\rm ref}}{b_R}
                          \lesssim (1+m(r,R))^{-1/4} .
               \qquad}                                               \tag{1}
$$
任一固定的格点双腿也有此结论，费用常数可依赖该表。把原点另取在距两点正距的位置，使支撑条件成立。固定表可用固定合格 $r$ 及依赖表的常数，真二荷的小位移则由[位移估计 (3)](relay.md#只在指定的几个半径使用裂腿)处理。

以下还有适用于**带符号**的外表对照。令 $Q=2y$ 或 $Q=y'+y''$，$y',y''\in y+Q_{C_0 r}$，$d_Q=1$ 或 $d_r$，与[两种外端](relay.md#两端与三类向量)一致。则
$$
       \left|\left\langle
             (Z_{r,\pi}-\lambda_{r,\pi} z_o^2)\overline{z^Q}
                    \right\rangle\right|
                \lesssim \frac{b_R^2}{d_Q}(1+m(r,R))^{-1/2}.         \tag{2}
$$
这里 $Q$ 本身含两枚正标签，允许任意有界总变差的实权组合，取统一的 $d_Q$。内部 $\pi$ 含正负权时常数仍然一致。

## 一个 Bessel 界

沿用[中介的内积](relay.md)，令 $L=b_R^2/d_Q$。在每个合格 $r\ll s\ll R$ 的小盒 $s e_3+Q_{\epsilon s}$ 内取 $z_s$ 均匀。置
$$
        D_s=e-W_s,\qquad
        \mu_s=d_r\sum_T\pi(T)\,\mathbb E_{z_s}
                                \frac{F(T,2z_s)}{K(z_s)} .
$$
第二个数与外端、$R$ 均无关。由[两端上界](relay.md#只在指定的几个半径使用裂腿)，$\mu_s$ 一致有界。对这些指标的任意实数 $\xi_s$，
$$
                   \left\|\sum_s \xi_s D_s\right\|^2
                                     \lesssim\sum_s|\xi_s|^2 .
                                                                    \tag{3}
$$

确实当 $s\ll t$，在[跨壳式 (4)](relay.md#跨壳的误差)中只把 $K(z_t-z_s)$ 换为 $K(z_t)$，外端因子 $F(2z_t,Q)$ 不改动。得到
$$
          [W_s,W_t]=[e,W_t]+O(s/t).
$$
再用 $[e,W_s]=[e,e]+O(s/R)$ 得 $|[D_s,D_t]|\lesssim s/t$。倍率有界时由同壳范数界及 Cauchy 得同样结论，只改常数。两侧行和都一致有界，即得 (3)。

取[普通两腿中介](relay.md#两端与三类向量) $U$，把那里的权改成
$$
               \pi_*(T)=\pi(T)\,\frac{a_r b_r}{F(P,T)} .
$$
由[三点下界 (1)](../../embedding/association/harmonic-bridge.md#结论)仍满足所需的密度界。因此 $\|U\|\lesssim1$。取 $T$ 为内中介、$2z_s$ 为外中介，用[跨壳式 (4)](relay.md#跨壳的误差)，得到
$$
 \begin{split}
      [e,U]&=\frac{\langle Z_{r,\pi}\overline{z^Q}\rangle}{L},\\
      [W_s,U]&=\mu_s\,\frac{F(P,Q)}{L}+O(r/s+s/R).
 \end{split}
$$
确实三因子的主项中 $F(P,T)$ 正好抵消，外因子 $F(2z_s,Q)$ 的移动付 $O(s/R)$。中间因子至多 $C b_s^2/d_r$，故把跨壳余项乘上它并除以 $L a_r^2 K(z_s)$ 后，至多 $C a_s/a_r\lesssim r/s$。由 (3) 的对偶形式及几何尾，
$$
  \sum_{\substack{s\in\mathcal R\\r\ll s\ll R}}
        \left|
           \frac{\langle Z_{r,\pi}\overline{z^Q}\rangle
                               -\mu_s F(P,Q)}{L}
        \right|^2\lesssim 1 .                                       \tag{4}
$$

## 消除外端

先取 $Q=2y$，此时 $F(P,Q)=L$。左边第一项的序列 $\langle Z_{r,\pi}\bar z_y^{\,2}\rangle/L$ 有界。任一聚点 $\lambda$ 都满足
$$
       \boxed{\qquad
             \sum_{\substack{s\in\mathcal R\\r\ll s}}
                           |\mu_s-\lambda|^2\lesssim1.
                 \qquad}                                           \tag{5}
$$
只需先保留 (4) 的任一有限部分。因此聚点唯一，给出 $\lambda_{r,\pi}$。当 $\pi$ 为所述两座小盒上的均匀概率积时，对任意充分大的 $R$ 有
$$
                   d_r\sum_T\pi(T)F(T,2y)\gtrsim b_R^2.
$$
两根都取在第一盒时用[单个远二荷的平均下界 (3)](../exact.md#先打开远端)，取盒中固定比例的二进内盒即可。对其中两点用以 $y$ 为锚的[无系数三角 (3)](../pole/split.md#裂腿三角和短段)，经第二盒的一点分拆，$G$ 分母之比有界。对三个点独立平均，给出所需的异盒下界。

取任一允许的 $Q$。在 (4) 用 (5) 及 $F(P,Q)\lesssim L$ 把所有 $\mu_s$ 换为 $\lambda_{r,\pi}$，右端仍为常数。左端各项已相同，且至多删去靠两端的固定数目指标。因此得到 (2)，当指标很少时直接用两端上界。用 $Q=2y$ 及 $Q=\theta T$ 的线性组合读出以 $Z_{r,\pi}-\lambda_{r,\pi} z_o^2$ 作两端的反射平方，证明 (1)。

系数与所选坐标主轴无关。确实可把 (2) 推广到外端 $y$ 沿任一固定方向 $a$，只须 $|a|\asymp 1$ 且 $a\cdot e_3\le0$，取最近格点 $y=[R a]$。此时同壳反射仍将 $P,Q$ 留在同侧，跨壳和内积式不变。位移界可用主投影最大的有号坐标轴 $e$，再用两条 $e\pm e_j$，取符号使外端投影的绝对值不减。故 (4) 仍以同一 $\mu_s$ 成立。现令 $Q=2y$，有 $F(P,Q)=K(y)\asymp b_R^2$，并不必恰等于 $b_R^2$。沿 $e_1$ 与 $e_2$ 就得到同一系数。将中介盒改在其它带号坐标轴，取相互重叠的允许方向即可覆盖整个单位球。常数始终可取一致。特别 $K(y)$ 作分母时，(2) 也给任意 $|y|\asymp R$ 的一致误差。

若希望 (1) 在所有小倍率下有关于 $R/r$ 的统一速率，可在合格半径中保留正下密度的终点 $R$，使每段 $[l,R]$ 有至少 $c\log(R/l)-C$ 个合格半径。由[正幂下界](../endpoint/power.md)取 $\eta$ 更小，在 $Y_R/R^\eta$ 的二进纪录处有 (1) 所需的增长条件，且纪录指标有正下密度。这里用 $Y_{2R}/Y_R$ 一致有界。再按[从末端删去稀段](../virial/slope.md#两项同时的单向比较)选终点即得。这时 (1) 的右边可写为 $C(1+\log(R/r))^{-1/4}$，(2) 的相对误差为 $O((1+\log(R/r))^{-1/2})$。此处不需三荷二点与前两荷的比趋于零。
