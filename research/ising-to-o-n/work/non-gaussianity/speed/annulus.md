# 只按振幅的对数留出环带宽度

**研究稿，待复核。** 取[浅层估计](layer.md)的临界 XY 全格自由态。令 $n>m\ge0$，$R=2^n$、$s=2^m$、$N=n-m$。沿用[环带乘积](../../large-charge/annularproduct.md)的普通单端访问概率 $P(x)$，并置
$$
 B=\sum_{s<|x|\le R}G(x)^2,\qquad
 D=\min\left\{\sum_{s<|x|\le R}K(x),\
                    \sum_{s<|x|\le R}P(x)^2\right\},\qquad
 A=2+\max_{0\le j\le n}2^{-3j/2}X_{2^j}.
$$
关于 $P$ 的项是两条独立普通单端链在环带内的平均不同交点数。

## 结论

存在模型常数 $C$ 使
$$
 \boxed{\qquad
 N\ge C\log A\cdot \log(2+\log A)
          \quad\Longrightarrow\quad BD\gtrsim N^2 .
 \qquad}                                                            \tag{1}
$$
另对每个 $\epsilon>0$ 都有
$$
 \boxed{\qquad
 N\ge C_\epsilon\log A
      \quad\Longrightarrow\quad
         (B/N)^{1+\epsilon}D/N\gtrsim_\epsilon1 .
 \qquad}                                                            \tag{2}
$$
不用四点 Wick 反设。例如若 $A\le(\log R)^C$，(1) 对每个固定 $0<\alpha<1$ 的内半径 $R^\alpha$ 成立，乃至可取 $R\exp[-C'(\log\log R)\log\log\log R]$，$C'$ 充分大。若只知 $A=R^{o(1)}$，则任意固定 $\alpha$ 仍有 (2)。这些结论直接由向上取整内半径的二进指数得到。[原环带估计 (1)–(2)](../../large-charge/annularproduct.md)没有对 $A$ 加条件，允许的内半径较小。

## 换成定长的指标退移

用[一臂权](arm.md)的 $A_i,L_i,V_i,q_i^*$，另写
$$
 a_i=2^{3i/2}g(2^i),\qquad Z_i=2^{-i/2}Y_{2^i},\qquad
 h=\lceil C_0\log_2 A\rceil,
$$
$C_0$ 足够大。由[浅层下界 (1)](layer.md)及[平滑荷比 (1)](../../large-charge/chargeratio.md)，对 $h\le i\le n$ 有
$$
                    1\lesssim a_i Z_i q_{i-h}^*,                    \tag{3}
$$
因为该文在每个 $i$ 只须用截至 $i$ 的历史上确界。易有 $a_i\lesssim Z_i\lesssim A$、$a_i\lesssim A_i\le L_i$，并且 $q_i^*\lesssim1$。可设 $N\ge16h$。

令 $b=m+h$、$W(t)=\sum_{j=b}^t a_j^2$，则
$$
               W(n)\lesssim B,\qquad
               \sum_{j=b}^n V_j^2\lesssim D+C A^2 2^{-h/2}.
                                                                    \tag{4}
$$
第一式用一范数壳。第二式沿用[环带单步估计 (3)](../../large-charge/annularproduct.md#环带上的单步估计)的分配。逐 $j$ 选取达到 $V_j$ 的 $l$，则 $V_l=v_l$，按 $l$ 求和每个纪录只付 $C v_l^2$。若 $l\ge m+c$，用[荷二纪录 (2a)](../../large-charge/kernelvisit.md)和一范数壳 $2^{l-2}<|x|_1\le2^{l-1}$，两个平方和在该壳都至少为 $c'v_l^2$，取 $c$ 足够大使这些壳落在所需环带。若 $l<m+c$，用 $v_l\lesssim a_l\lesssim A$ 代替原先的红外界，对 $j\ge b$ 付 $C A^2 2^{-(j-m)/2}$ 即可。

(3) 在 $i=n$ 给 $q_j^*\gtrsim A^{-2}$ 于 $j\le n-h$，同式在 $i=j$ 给 $a_j\gtrsim A^{-1}$ 于 $j\ge b$。故 $b\le j\le n-h$ 上 $V_j=q_j^*L_j\gtrsim A^{-3}$。取大 $C_0$ 后 (4) 的误差可吸收，得到
$$
              D/N\gtrsim A^{-6},\qquad
              (q_t^*)^2 W(t)\lesssim D\quad(b\le t\le n).
                                                                    \tag{5}
$$
第二项用 $q_t^*\lesssim q_j^*$ 于 $j\le t$。

## 宽度按几何级数分配

任意 $b+h\le u<t\le n$，有
$$
 W(t)\gtrsim(t-u)/q_{u-h}^*
             \gtrsim(t-u)\sqrt{W(u-h)/D},\qquad W(t)\gtrsim t-u .
                                                                    \tag{6}
$$
确实，由 (3) 有 $Z_i^2\gtrsim1/q_{u-h}^*$ 于 $u\le i\le t$。将轴向和在 $2^b$ 截开，
$$
 Z_i\le C 2^{-(i-b)/2} A+C\sum_{j=b}^{i}2^{-(i-j)/2} a_j .
$$
首项由 $i\ge b+h$ 可压到 $Z_i$ 下界的一半，余项平方求和至多 $C W(t)$。与 (5) 合并即得 (6)。

若 $k\ge1$ 且 $N\ge16(k+1)h$，取
$$
 t_0=n,\quad u_j=t_j-\lceil N 2^{-j-2}\rceil,\quad
 t_{j+1}=u_j-h\qquad(0\le j<k).
$$
有 $t_k\ge m+N/4$，故 $W(t_k)\gtrsim N$。依次用 (6) 得
$$
      B/N\gtrsim W(n)/N\gtrsim (N/D)^{1-2^{-k}} .                    \tag{7}
$$
常数与 $k$ 无关，因为 $\sum_{j\ge0}(j+2)2^{-j}<\infty$。取只依赖 $\epsilon$ 的 $k$ 使 $1/(1-2^{-k})\le1+\epsilon$，再用 $B/N\gtrsim1$ 即证 (2)。取 $k=\lceil\log_2(2+\log A)\rceil$，(5) 保证 $(D/N)^{2^{-k}}\gtrsim1$，故 (7) 给 (1)。

这里每步只退 $h$ 个指标以交付荷比，余下的宽度可以独立选取。尚未把 (1) 的宽度降到任意固定倍率，也未在仅知 $A=R^{o(1)}$ 时删掉 (2) 中的 $\epsilon$。
