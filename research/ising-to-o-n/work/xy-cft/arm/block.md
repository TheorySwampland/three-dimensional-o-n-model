# 两级好行给本格标记质量的严格折扣

**研究推导，待复核。** 沿用[当前图上的标记](palm.md#记号)及[单弱腿的上包络](inherit.md#传递上界)。取 $s,t$ 为两枚[联合纪录](../virial/slope.md#两项同时的单向比较)，$1\ll t\le s/100$。$B$ 为边长 $s$ 的格块，$P,V_1,V_2,V$ 和整格误差 $E(q)$ 如[局部占据](palm.md#结论)，$f$ 是任意非负有限权。给定常数 $K$。

## 局部条件及结论

对每个 $i\in B$，在 $B\cap(i+Q_t)$ 内取两座边长 $\lfloor t/16\rfloor$ 的小格块 $V_1^i,V_2^i$，要求与 $i$ 及相互间都至少相距 $t/4$。可沿从 $i$ 向较远面的方向取。写 $P^i=i+Q_{2t}$ 及
$$
 \begin{aligned}
    e_i(q)={}&
     \operatorname{av}_{v\in P} (G_\infty-G)(i,v)/g_s\\
    &+\left(\operatorname{av}_{v\in P^i}(G_\infty-G)(i,v)
           +\operatorname{av}_{v,w\in P^i}(G_\infty-G)(v,w)\right)/g_t\\
    &+\operatorname{av}_{u\in V_1^i,v\in V_2^i}
                 (C_\infty-C)(2i-u-v)/(b_t g_t) .
 \end{aligned}
$$
令
$$
         I=\{i\in B:e_i(q)\le \epsilon,\quad
                                P_i(s;q)\le K A_i\}.
$$
此处 $P_i(s;q)$ 为 (2) 的量，不是集合。若 $d_s/d_t$ 充分小，$\epsilon$ 充分小，$E(q)\le\delta$，则有 $c>0$ 使
$$
 \boxed{\quad
   \sum_{i\in B}\int T_i(1-e^{-D_B/\Gamma_s})\,d\mu^q_{ff}
       \ge c\left(\sum_{i\in I}H_i-\tfrac14\sum_{i\in B}H_i\right).
 \quad}                                                             \tag{1}
$$
$\epsilon$ 与 $d_s/d_t$ 的阈值只依赖模型、纪录常数和 $K$。此后 $\delta,c$ 可以依赖 $s/t$ 的上界，取定后与格距无关。条件仅涉及当前受损图。特别地，当 $E(q)$ 过大时也可将 $I$ 定义为空集而保留 (1)。

## 第一根附近加另一条探针

固定 $i\in I$，可设 $H_i>0$，于是 $A_i>0$。由 $P_i(s;q)\le K A_i$ 对每个 $y\in V$ 有
$$
                  W_i(y)\le C_K b_s A_i.
$$
由于 $e_i(q)$ 的首项小，至少一个 $y$ 有 $G(i,y)\gtrsim g_s$。由同号三角得
$$
        H_i G(i,y)\lesssim A_i W_i(y),\qquad
                        H_i\lesssim_K d_s A_i^2 .
$$
任意窗 $f$ 的同号三角也可将 $f$ 接成一枚弱点送强度到零。对任意 $y\in V$ 写
$$
                   h=\frac{H_i}{b_s A_i},\qquad
                   F=f+h\,\delta_y.
$$
有
$$
      A_i\le A_i(F)\lesssim_K A_i,\qquad
      H_i(F)=H_i+2hW_i(y)+h^2 C(2i-2y)\lesssim_K H_i,               \tag{2}
$$
其中 $C(2i-2y)\lesssim b_s^2$ 由增边与纪录界。

在 $V_1^i\cup V_2^i$ 有一子集 $B_i$，$|B_i|\gtrsim t^3$，满足
$$
     G(i,w)\gtrsim g_t,\qquad
     A_w\lesssim A_i,\qquad W_i(w)\gtrsim A_i b_t
                                         \quad(w\in B_i).           \tag{3}
$$
由 $e_i(q)$ 的末两项，在 $P^i$ 用[可用位置 (2)–(3)](palm.md#可用位置)对已给的 $i$ 执行同一选择。具体而言，$i$ 的实际 $A_i$ 至少是 $P^i$ 好行的 $A$ 平均的固定倍数。两枚局部端 $u,v$ 除去少量坏行和 $A$ 过高的位置，仍有正比例的点对使
$C(2i-u-v)\gtrsim g_t b_t$，
且 $G(i,u),G(i,v)$ 均有下界。每对用同号三角得到一枚符合 (3) 的端。选择与 $y$ 无关。

现在 $A_w(F)\le A_w+C h g_s\lesssim_K A_i(F)$，
$W_i(w;F)\ge W_i(w)\gtrsim_K A_i(F)b_t$。故在 $B_i$ 上用[一行同号裂腿 (4)](palm.md#一行同号裂腿)，根为 $i$，同一端窗取 $F$，得到
$$
                  \operatorname{av}_{w\in B_i}M_{iw}(F)
                                \lesssim_K H_i(F)/d_t.              \tag{4}
$$

## 三荷与二点损失

按[保留一枚标记](../pressure/mass.md#在原测度保留一条配对)切开 $i$，并在余图读 $w\to y$，再用[固定反号源的同号比](../axis/shift.md#反号源固定后的同号比)，
$$
 \begin{aligned}
       \int T_i G^{q-T}(w,y)\,d\mu^q_{ff}
          &\le \tfrac12 C(2i+w-2f-y)\\
          &\le \frac{C(2i+w-3F)}{6h}\\
          &\lesssim \frac{H_i(F) M_{iw}(F)}{h A_i(F)} .
 \end{aligned}
$$
在 $B_i$ 上平均，(2)、(4) 及 $h$ 的选择给右侧至多
$$
                   C_K b_s H_i/d_t=C_K g_s H_i d_s/d_t .
$$
因此以 $B_i,V$ 定义[小响应检测量](palm.md#结论) $J_i$，用 $d_s/d_t$ 充分小，有
$$
           \int T_i\mathbf1_{\{J_i>\eta g_s\}}\,d\mu^q_{ff}
                                                     \le H_i/8 .
$$
此处 $\eta$ 为所引文不依赖盒比例的阈值。对不在 $I$ 中或 $H_i=0$ 的根，随意给出其 $B_i$。选 $u>0$ 充分小使[局部占据 (1)](palm.md#结论)右侧至多 $\sum_{i\in B} H_i/16$。由 $\int T_i\,d\mu^q_{ff}=H_i/2$ 得
$$
   \sum_{i\in I}\int T_i \mathbf1_{\{D_B>u\Gamma_s\}}\,d\mu^q_{ff}
         \ge \tfrac38\sum_{i\in I}H_i-\tfrac1{16}\sum_{i\in B}H_i.
$$
乘 $1-e^{-u}$，放宽常数即为 (1)。
