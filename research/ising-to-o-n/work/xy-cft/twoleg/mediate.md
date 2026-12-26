# 固定对面整团时缩小本侧的一部分标签

**原格推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$ 的全格态。取[非零磁极限 W](../normalization.md)。把[中介窗的定向数内积](../multiplication/lower.md)用于只缩小本侧的一部分同号腿，所有未动的对面腿可以固定。单独缩一枚时，任意宽度比都只付固定常数。多枚同缩时的原格主幂上盖另用[柱曲率 H](../../os/vector/twist.md)。

## 标签和结论

以点名表示单位荷，$C(P)=E_\infty z^P$，$U_t$ 表 $Q_t$ 上均匀概率，每次出现独立求和，$a_t^2=g_t=G_\infty(0,t e_1)$。取
$$
                     1\le d\le D,\qquad h\ge C_* D
$$
为整数，$C_*$ 为充分大的绝对常数。固定 $m\ge1,\ b\ge0$，写 $k=m+b$。令 $Y$ 为对面 $Q_{h/10}(2he_1)$ 中任意 $k$ 枚负腿的位置和。$P$ 为本侧 $Q_{\lfloor D/16\rfloor}$ 中任意 $m$ 枚正腿，允许位置重复。另取
$$
 W=\operatorname{unif}
      (Q_{\lfloor D/16\rfloor}(\lfloor3D/4\rfloor e_1)) ,
      \qquad \mathcal B_m(P,D)=g_D^{-m} C(P-mW).
$$
$D$ 取充分大，舍入可以固定一个下限。则
$$
 \boxed{\qquad
    c_k\mathcal B_m(P,D)
       \le \frac{C(P+bU_D-Y)}{C(kU_D-Y)}
       \le C_k .
 \qquad}                                                            \tag{1}
$$
这里 $\mathcal B_m$ 用另一个宽度 $\asymp D$ 的宏观分离窗也只改变常数。特别 $m=1$ 时由普通二点，$\mathcal B_1\asymp1$。因此在 $b$ 枚独立宽窗标签之外任选一枚，指定在内区任一格点也有固定倍的反向比较。

若另假设 H，取 $p_m$ 如[伸缩磁团的主幂](../multiplication/exponent.md)，$\gamma_m=p_m-m\Delta$。对任意 $\epsilon>0$，
$$
 \boxed{\qquad
        c_{k,\epsilon}(d/D)^{\gamma_m+\epsilon}
        \ \le\ \frac{C(mU_d+bU_D-Y)}{C(kU_D-Y)}
        \ \le\ C_k .
 \qquad}                                                            \tag{2}
$$
所有常数与 $h/D$、$d/D$ 及 $Y$ 的内部几何无关，故也可把 $Y$ 按任意非负权联合平均。

## 中介计算

(1) 的上界就是[同侧逐腿 (1)](width.md#一根内腿)。为证下界，先将 $b$ 枚未缩标签限制在 $W$，费用是固定的概率比例。记 $B$ 为这 $b$ 枚实际位置之和，$T,S$ 为 $W$ 中各取 $m$ 枚的两份中介表。$B,T,S$ 独立取样。令
$$
        X=C(P-mW),\qquad Z=C(kU_D-Y).
$$
下面用到两项统一上界。对任意点表 $V$ 都是指其各位置在 $W$ 的支撑中。若表长为 $m$，
$$
                           C(P-V)\lesssim X .                      \tag{3}
$$
若各点两两相距至少 $\delta D$，则该式也有反向，常数可依赖固定的 $\delta>0$。这是[任意同号内团与远模板 (2)](../winding/template.md)，因内团半径远小于 $W$ 到内团的距离。若表长为 $k$，按[同侧逐腿](width.md#一根内腿)，
$$
               C(V-Y)\lesssim Z,\qquad
               E_{B,T} C(B+T-Y)\gtrsim Z.                         \tag{4}
$$
第二项是将目标窗取为 $W$，每次只动一根腿。由 (4) 首项，取 $\delta$ 足够小，$T$ 中有点对距离不到 $\delta D$ 的贡献至多为第二项的一半。这里先固定 $\delta$，再令 $D$ 大到碰撞概率上界 $C_m(\delta+D^{-1})^3$ 足够小。因此
$$
                E_{B,T}[C(P-T) C(B+T-Y)]\gtrsim X Z .
$$
取 $Q=Y-B$。对固定 $B$，按[定向数 Gram 式 (1)](../pole/gram.md#有限图内积)，取向量 $N_{P-Q}$ 和 $E_T N_{P+Q-2T}$。$Q$ 是有正负号的整数表，净荷为 $m$，内积恒等式只用和差分别可被二整除。对内积及 $B$ 的平均作 Cauchy 得
$$
  (X Z)^2
    \lesssim E_B C(P+B-Y)\,
              E_{B,T,S}[C(T-S) C(P+Y-B-T-S)] .                    \tag{5}
$$
固定第二因子内的所有标签，先按 $P$ 的[实际配偶分组](../stress/ring.md#保留真实配对)。因 $B,T,S$ 都远离 $P$，无论 $P$ 中各点如何重合，均有
$$
   C(P+Y-B-T-S)
     \le\!\!\sum_{\substack{V+V'=B+T+S\\ |V|=m}}
                      C(P-V) C(Y-V')\lesssim X Z .
$$
子集按标号计，$V'$ 恰有 $k$ 枚，最后用 (3)、(4)。另有 $E C(T-S)\lesssim g_D^m$，由复 Wick 及普通二点行和。代回 (5) 即得
$E_B C(P+B-Y)\gtrsim g_D^{-m}X Z$。恢复到 $bU_D$ 即证 (1)。这一步预先把 $B$ 限在与 $P$ 分离的区域，避免重分配时把内点对的短距离奇性送入 (3)。

若 $d\le D/16$，对 (1) 的 $P$ 按 $mU_d$ 平均。由[一端缩宽的原格下界](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)及模板比较，
$$
           g_D^{-m} C(mU_d-mW)
               \gtrsim_{\epsilon} (d/D)^{p_m-m\Delta+\epsilon}.
$$
确实原式用 $a_d^m a_D^m$ 作单位，换成 $g_D^m$ 后再用普通二点的正规变化，先把两处的指数损失各取足够小。若 $D/16<d\le D$，直接在[逐腿比较](width.md)中取 $U_d$ 为目标窗。有限个小 $D$ 亦如此。证明 (2)。

## 宽度轮廓与角度

使用[两窗混合](mixture.md)中同一列 $h,d,D,M$ 及 $E_{m,b}$ 的记号，$0<\beta<\alpha$。在 (2) 中各端各用一次，得到
$$
 \boxed{\qquad
       f_{m+b}(\beta)\le E_{m,b}
         \le f_{m+b}(\beta)+\gamma_m(\alpha-\beta).
 \qquad}                                                            \tag{6}
$$
例如 $E_{1,b}=f_{1+b}(\beta)$，且用一枚窄标签替掉宽标签后，与原宽团的归一化反射内积有固定正下界。后一断言直接用 (1)，只动反射前一侧。对于固定 $k=m+b$，$0\le i\le k$ 时 $E_{i,k-i}$ 随 $i$ 不减，仍由[逐腿换宽](width.md)，而且由[同阶对数凹性 (1)](../operator/corner.md#固定阶数下逐个换腿)可知该列凸。因此加入一枚窄标签的增量还满足
$$
  0\le E_{i,k-i}-E_{i-1,k-i+1}
      \le\min_{i\le l\le k}
             \frac{\gamma_l}{l-i+1}\,(\alpha-\beta).
$$

另置 $N_j(t)=\|U_t^j\|_{\vartheta_h}$，$a_j(\alpha,\beta)$ 是
$$
       \log_M \frac{ N_j(d) N_j(D)}
                      {E_\infty[U_d^j\vartheta_h\bar U_D^j]}
$$
的任一子列极限。取 $m=j,b=0$，仅在一侧用 (2)，另一端固定，得
$$
 \boxed{\quad
      0\le a_j(\alpha,\beta)\le
       \min\left\{ f_j(\alpha)-f_j(\beta),\,
                 \gamma_j(\alpha-\beta)-f_j(\alpha)+f_j(\beta)\right\}.
 \quad}                                                            \tag{7}
$$
第一项用宽度上盖在宽的一侧换入窄窗，使交叉配对至少为 $c_j N_j(d)^2$。第二项用 (2) 换窄的一侧，交叉配对至少为 $c_{j,\epsilon}(d/D)^{\gamma_j+\epsilon}N_j(D)^2$。令 $\epsilon\downarrow0$ 得 (7)。特别 $f_j$ 的斜率在 $[0,\gamma_j]$ 中，出现角度损失的区间须同时离开两个端值。本页没有把该斜率的下界提升到随 $j$ 超线性增长的量。
