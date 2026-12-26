# 红外单极场的普通概率与实背景联络

**研究推导，待复核。** 取[含磁点的联合整函数](functional.md#取限)的同一质量列和共同子列，$0<p<3/2$。在固定物理尺度，真点单极有异号碰撞的指数奇性，[另一个涡线角场](../lattice/phase.md#结论)虽有普通概率，却完整去掉了 Maxwell 交叉项。本页证明，两种读法在所选红外联合律中给**同一个磁场**，包括全部重合测试。

## 结论

令 $h$ 为任意实光滑紧支一形式，写
$$
           \chi(h)=\mathcal B(0,0;h).
$$
有 $\chi(h)\ge\exp\{-\tfrac12\operatorname{Var}Z(h)\}>0$。存在一份普通复随机分布 $\Phi^h$，所有光滑紧支窗 $g_\pm$ 上
$$
  \boxed{\qquad
       \mathcal B(g_+,g_-;h)
          =\chi(h)\,
                 \mathbb E_h e^{\Phi^h(g_+)+\overline{\Phi^h}(g_-)} .
          \qquad}                                                   \tag{1}
$$
$\overline\Phi(g)=\overline{\Phi(\bar g)}$。彼此不同的 $h$ 允许不同的概率。每份律由矩唯一确定，整体转角不变。对实光滑紧支 $\xi$ 有
$$
              \Phi^{h+d\xi}\ \overset{\rm law}=\ e^{-i\xi}\Phi^h.
                                                                    \tag{2}
$$
任意正负单位点表的极限矩核还满足
$$
        |\mathbb E_h\prod_i\Phi^h_{b_i}(x_i)|
                      \le \mathbb E_0\prod_i\Phi^0_{b_i}(x_i)
                                                                    \tag{3}
$$
于互异点处，$\Phi_+=\Phi,\Phi_-=\overline\Phi$。这是矩核的记号，不要求样本在单点取值。因而对任意复窗 $g$，
$$
       1\le\mathbb E_h e^{2\Re\Phi^h(g)}
                 \le \mathbb E_0 e^{2\Re\Phi^0(|g|)} .
$$
右端可按有界紧支窗的矩逼近解释。$h=0$ 得[反射正](functional.md#反射和局域荷)的磁场普通概率。这里没有把磁场和真实磁通放在同一个普通正概率上。

## 概率的具体实现

在每个固定 $L$，读原齐次 GG 的[连续涡线角、横向场联合概率](../lattice/phase.md#结论)，记为 $V_{\pm1},B$，$V_{-1}=\overline{V_1}$。置
$$
      h_L=L^{-1}h(\cdot/L),\qquad
      \zeta_h=(-\Delta)^{-1}\operatorname{div}h .
$$
对这份概率乘 $e^{B(h_L)}$ 再归一。该实指数的期望为
$e^{c_e^2\|\Pi_T h_L\|_2^2/2}\,\chi_L(h)$，
其中 $\chi_L(h)=E_0 e^{i Z_L(h)}$，$c_e=e/(2\pi)$。由[双副本 (4)](../gauge/duplicate.md#扇区与源)，$\chi_L(h)$ 被真空方差给出的高斯特征函数从下控制。于是它的极限满足上述正下界。在这份倾斜概率中取
$$
          \Phi_L^h(g)=\frac1{L^3s_L}
                  V_1\big((e^{i\zeta_h}g)(\cdot/L)\big).
$$
注意 $\zeta_{h_L}(X)=\zeta_h(X/L)$。有
$$
 \mathbb E_{L,h}\prod_i\Phi^h_{L,b_i}(x_i)
  =\exp\left\{\frac{\pi}{e^2 L}
               \sum_{i<j}\frac{b_i b_j}{|x_i-x_j|}\right\}
     \frac{M_{L,\boldsymbol b}(\boldsymbol x;e^{i Z_L(h)})}
          {\chi_L(h)} .                                             \tag{4}
$$
由[角场公式 (1)](../lattice/phase.md#结论)和[点核公式 (2)](../current/unique.md#结论)相除，横向高斯价消去，确定相位由 $(u_q,h_L)=\sum_i b_i\zeta_h(x_i)$ 消去，余下即 (4)。其右端的比值取模不超过 $M_{L,\boldsymbol b}(\boldsymbol x;1)$，按[带荷特征值比较 (3)](../gauge/duplicate.md#扇区与源)先在原格作。故在互离紧集上，(4) 有所需极限，且给出 (3)。下面控制趋近碰撞的区域。

## 任意微观距离上的支配

记 $d_i=\min(1,\min_{m\ne i}|x_i-x_m|_\infty)$，$\bar p=\max(p,\Delta_1)$，其中 $\Delta_1$ 是[逐点短距指数](../lattice/index.md#级数)，小于 $3/2$。对每个固定 $k$，(4) 绝对值有可积上界
$$
                              C_k\prod_i d_i^{-\bar p}.             \tag{5}
$$
此处点在整个连续空间中，间距可以远小于 $1/L$。只需处理去掉 Maxwell 交叉项后的纯点核。

按[逐点决定棋盘深度](branch.md#按点决定停在哪个胞)作边长 $L,L/B,\ldots,d$ 的嵌套网格。这次最小胞内允许多点。若 $L d_i\ge d$，给第 $i$ 点指定不超过 $L d_i$ 的最大网格边长 $a_i$。若 $L d_i<d$，则在边长 $d$ 停下，允许其胞内有其它点。选一个平移，使每一指定点离相应终端胞的各壁至少 $c_k a_i$，其中近点取 $a_i=d$。存在性只需在顶层盒内按平移平均，对每点禁去总比例 $O(c_k)$，再把原格偏移取整。所有终端非空胞互不相交。原格点可先逼近给定互异位置，因有壁距余量，所需归属固定不变。不同终端胞的点在物理坐标中至少相隔 $c_k d$。故去掉它们之间全部 Maxwell 项只损失 $C_k$。

若某点占有单点终端胞且 $c_k a_i\ge d$，镜像该胞后选与 $c_k a_i$ 可比的较小网格，再按[两种余数](grid.md#任意分离点表)付 $U_1$。用[联合上界](joint.md#选取与结论)，逐点除 $s_L$ 后费用至多 $C_k d_i^{-p}$。若 $c_k a_i<d$ 且该点独占一胞，则可用固定尺度镜像上界，费用至多 $C_k/s_L\le C'_k L^p$，此时 $L d_i$ 有固定上界。

余下的 $d$ 胞含一组近点，记原格荷表为 $q$，它可以非中性。按[八胞比较 (2)](../bound/chess.md#结论)及[从八胞回到单胞](../bound/chess.md#从八胞回到全格)，未乘定标的镜像根至多
$$
            C_k\exp\{-E(q)/(2c)-\mathcal D_{\le1}(q)\}.
$$
镜像之间有共同壁距，只在组内保留全部短距相互作用。各点乘 $\mathcal Z_{1,N}$，组内 Maxwell 项在固定位置的格距极限恰与 (4) 的确定指数抵消。余下行列式给
$$
     C_k\epsilon^{-m\Delta_1} e^{-\mathcal D_{\le1}(q)}
        \le C'_k\prod_{i\in q}
                       \min(1,\epsilon\vee D_i)^{-\Delta_1},
$$
$m$ 为组内点数，$D_i$ 是组内最近物理距。由[近点的根点球估计 (2)](../lattice/vortex.md#穿过重合点)，在每个偶长 $l\le\epsilon^{-2}$ 选最近格距至少 $\sqrt l$ 的点，乘 $1/l$ 求和即可。逐点误差按 $O_k((\epsilon\sqrt l/D_i)^{1/2})$ 在选中的长度段可和；有限格桥误差也可和。本步不需该组总荷为零，因为上端已经截断。在该胞内 $L d_i\le d$，故
$$
       s_L^{-1}\min(1,D_i)^{-\Delta_1}
                                   \le C d_i^{-\bar p}.
$$
以上各项合并给 (5)。常数可随固定 $k$ 增长。所需与 $k$ 统一的矩增长界只在极限后使用[另一份粗网格证明](functional.md#点数的阶乘界)。

## 矩与整函数

按 (5) 和[有向图可积性](functional.md#点数的阶乘界)，普通角概率下每个固定磁矩收敛到 (1) 右边应有的系数。每个紧盒对光滑窗有共同二阶上确界估计，故局部 Fourier 求和给任意 $s>3/2$ 的 $H^{-s}_{\rm loc}$ 紧性，固定更高矩给一致可积性。极限由[阶乘界 (4)](functional.md#点数的阶乘界)及 (3)，对每一实线性组合 $Y$ 有
$\|Y\|_k\le C_Y k^{p/3}$。因而有限维律由矩唯一确定，各固定实指数均可积，展开给 (1)，整个所取子列都收敛至此概率。这里先用固定阶矩取限，未将角概率的有限 $L$ 指数矩作一致极限。利用[Ward 式](functional.md#反射和局域荷)和唯一性得 (2)。最后的指数比较逐矩用 (3) 与无荷转角对称即可。
