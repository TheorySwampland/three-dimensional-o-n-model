# 同号两团穿过一个中间盒的双向分解

**原格条件定理，研究推导待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$，给定[全格距非零磁极限](../normalization.md)及[整格正场压强](../wall.md)。前两节不假设反演或可见应力。记
$$
 \begin{gathered}
       C(P)=E z^P,\qquad
       a_r=\sqrt{C(0-r e_1)},\quad
       u_k(r)=\sqrt{C(k\cdot0-k\cdot r e_1)},\\
       m_P(r)=C_{\partial Q_r}(P),\qquad
       h_B(r)=C_{Q_r}(B).
 \end{gathered}
$$
位置为带重数的正标签，$k\cdot x$ 表 $x$ 上 $k$ 枚，$Q_r$ 为中心零、半径 $r$ 的格点立方体，下标为相应点硬钉正。每团的形状不限。

### 一张中间壳

固定 $k\ge1$。给 $k$ 枚正腿 $P$ 位于 $Q_{r/4}$ 内，另 $k$ 枚正腿 $B$ 全在 $Q_{H r}$ 外，$H$ 为只依赖 $k$ 及模型界的足够大常数。则
$$
        \boxed{\qquad
          C(P-B)\asymp_k m_P(r)\,h_B(r).
               \qquad}                                             \tag{1}
$$
这里 $B$ 的跨度与直径无上界。上界的常数可取一，在 $\partial Q_r$ 条件化，两侧分别用全正边界的条件均值上界。

下界取 $k$ 枚中介腿 $T$，各自独立地在 $Q_{8r}$ 内、第一坐标大于 $4r$ 的 $k$ 只固定正比例互离小盒均匀取点。$r$ 先取足够大。由[内团向外](../winding/group.md#任意固定分离模板)和[远团向内](inward.md)，
$$
       C(P-T)\asymp a_r^k m_P(r),\qquad
       C(B-T)\asymp a_r^k h_B(r).
$$
上界对这些盒中的任意 $k$ 点仍成立，包括重合。首个上界也可直接用[不要求分离的模板比较](../winding/template.md)。

再独立取同律表 $S$。用[定向数二次型 (4)](one-side.md#同壳取一次二次型)的原格形式，有
$$
 \begin{aligned}
  \big(E_T C(P-T)C(B-T)\big)^2
    &\le C(P-B)\, E_{T,S} C(T-S) C(P+B-T-S)\\
    &\le C(P-B)\, E_{T,S}\left[
          C(T-S)
            \sum_{\substack{U\sqcup V=T\sqcup S\\ |U|=k}}
                         C(P-U)C(B-V)\right].
 \end{aligned}
$$
第一行是[定向数内积](../pole/gram.md#有限图内积)对中介平均作 Cauchy，第二行是按 $P$ 的真实伙伴分组。每项的两团乘积至多 $C a_r^{2k}m_P(r)h_B(r)$，而 $E_{T,S} C(T-S)\le C a_r^{2k}$ 由复 Wick 及普通二点行和给出。左边至少为 $c a_r^{4k}m_P(r)^2 h_B(r)^2$，约去即得下界。对有限个不足的小半径，先一并把半径放大固定倍数，预先增大 $H$。$m_P$ 的两个值涉及有限个几何，均为正，$h_B$ 在放大后只增，故同样得到 (1)。

## 对所有内端使用同一个倍率

设 $P$ 同上，$R\ge r$。则有
$$
      \boxed{\qquad
           \frac{m_P(R)}{m_P(r)}
                  \asymp_k\frac{u_k(R)}{u_k(r)}
                    \asymp_k W_k(r,R).
                \qquad}                                             \tag{2}
$$
$W_k$ 是[两张锁角表间的第 $k$ 谐波](../wire.md#两张角表的共同转角)，$R=r$ 时取一。

取第一坐标大于 $(H+4)R$ 的固定分离模板 $B$，用 (1) 和[远模板](../winding/group.md#任意固定分离模板)得
$$
        m_P(R)\asymp a_R^{-k} m_P(r)h_B(r).
$$
改用 $P=k\cdot0$，右端仍是同一 $h_B(r)$。由[真荷全正值](../winding/crown.md) $m_{k\cdot0}(s)\asymp u_k(s)$，即得第一项。又有
$$
        m_P(R)\le W_k(r,R)m_P(r)
$$
因为先取 $P$ 在半径 $r$ 的预测，其模至多为 $m_P(r)$，再用[给定轨道的比较 (2)](../wire.md#两张角表的共同转角)。

反向对 $R\ge 256Hr$，用[两端软替换 (4)](../wire.md#各换一端)得到
$$
   W_k(r,R)\le
     \frac{C_k}{(r^3a_r)^k(R^3a_R)^k}
       \sum_{U\in Q_{16r}^k,\ V\in(Q_{2R}\setminus Q_{\lfloor R/2\rfloor})^k}
                                                      C(U-V).
$$
在半径 $64r$ 用 (1)，有
$$
     C(U-V)\lesssim m_U(64r)h_V(64r)
            \lesssim a_r^k \frac{C(k\cdot0-V)}{u_k(r)}
            \lesssim a_r^k a_R^k \frac{u_k(R)}{u_k(r)} .
$$
中间用 $U$ 的固定外模板及普通 Wick，并在 (1) 下界取 $P=k\cdot0$。末步是[同点真荷对允许重合的负腿](../pole/signal.md)及真荷全正比较。代回即得。若 $R/r$ 有界，直接用 $W_k\le1$ 及 $u_k$ 的固定倍率可比性。

于是 $W_k(r,s) W_k(s,R)\asymp W_k(r,R)$，对任意带荷读数的[逐角表预测上界](../wire.md#两张角表的共同转角)也可以直接采用 $C_k u_k(R)/u_k(r)$。

## 所有真实荷的幂次，不要求应力

若另有分离磁核共形，记 $L_k$ 为磁径向能量的荷 $k$ 谱底。对每个 $\epsilon>0$ 及 $1\le r\le R$ 有
$$
       \boxed{\qquad
          c_{k,\epsilon}(r/R)^{L_k+\epsilon}
               \le \frac{u_k(R)}{u_k(r)}
               \le C_{k,\epsilon}(r/R)^{L_k-\epsilon}.
           \qquad}                                                 \tag{3}
$$
特别 $u_k(n)=n^{-L_k+o(1)}$，同时得到每个 $m_P$ 的同一比值幂。上界由 (2) 和[两张硬壳上界 (1)](../wire.md)。下界的常数必须在固定倍率变大时仍可用于迭代，下面说明。

由[标准柱曲率](warm.md)及[径向计数](../screen/trace.md)有磁谱带有限维，故 $L_k$ 是本征值。用[纯词检测](../convex.md#只测纯荷词)，在半径 $1/4$ 的欧氏球内选非零互异位置表 $X$，各点为正荷一，使 $\xi=[Z(X)]$ 在 $L_k$ 有非零投影。令 $P$ 为 $r X$ 的格点表，$B$ 为 $R I X$ 的格点表，$I$ 是单位球反演。由 (1) 及 (2) 的同一计算，$R\ge 256 H r$ 时，
$$
           \frac{C(P-B)}{a_r^k a_R^k}
                         \le C_X\, \frac{u_k(R)}{u_k(r)} .
$$
这里 $m_P(r)\le C a_r^k$，$Q_{2R}$ 之外的固定模板 $B$ 用同点真荷上界。右边常数不依赖 $R/r$。

固定大整数 $b$，取 $R=br$，令 $r\to\infty$。由磁场分离收敛和 $a_{br}/a_r\to b^{-h}$，$h=L_1$，左边极限为
$$
        \bigg(\prod_{x\in X}|x|^{2h}\bigg)
            \langle \xi,b^{-D}\xi\rangle\ \ge\ c_X b^{-L_k}.
$$
反演共轭的每个外点权为 $|x|^{-2h}$，这里 $D$ 是径向能量。故可先固定 $b$ 足够大，使全部充分大的 $r$ 上
$u_k(br)/u_k(r)\ge b^{-L_k-\epsilon}$。逐层相乘，起始有限段和末段一个固定倍率均用真实荷的固定倍率比较，就得 (3)。

没有从 (3) 直接推断正规变化。任意固定 $k$ 若另有严格二阶差，可进一步比较同号团的方向。
