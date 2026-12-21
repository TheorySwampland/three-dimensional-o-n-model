# 同一项首次入盒筛选的两种一步代价

**研究推导，待复核。** 沿用[高度记录 (2)](record.md#实际记录的规则)和[换端 (2)](transfer.md)的记号。三维临界自由 XY，假设 W 且没有纯接触子列。固定 $M=2^k$，$s=M^{n-i}$，$\mathsf P_j=P(j)$ 表示当前主层内的辅助质量，$P_i$ 仍为原始主层质量。$r_j=2^{-j}s$，$C$ 是当前主层的胞。

存在固定 $0<\nu<1/4$ 使下述选择可行。给定 $0<\eta<\nu$、任意充分小的 $\tau>0$，取 $a=1-\tau/2$。可取扰动振幅参数 $\delta_0$ 充分小、$M$ 充分大固定，使 $i,n-i$ 都充分大时，有
$$
 \boxed{\begin{aligned}
          P_{i+1}/P_i&\le M^{-\nu},\\
          P_{i+1}/P_i&\le M^\tau\sqrt{X_{s/M}/X_s}
          &&\text{若 } X_l/X_s\le M^{1+\eta}(l/s)^{1+\eta}
                                      \quad(1\le l\le s).
 \end{aligned}}                                                       \tag{1}
$$
第一式不需附加的尺度条件。两式使用同一份高度、相同的放大盒和筛选。下文 $K$ 取能使用[入盒后时间律](chain.md)及前方标记比较的充分大固定常数。

## 先取一个固定的幂

用[无需增长纪录的定向试验](../sectorstep/uniform.md)中的正幂证明。为列清所用的事件，给定 $\tau_C$ 的记录，在 $C$ 中将终点分到边长 $d$ 的胞 $D$。取 $e$ 为与 $e_C$ 内积至少 $1/\sqrt3$ 的带号坐标轴。对 $b\in D$ 置 $Y_d'=D+5d e$。从 $d_0=s/16$ 起按充分大固定二进公比 $M_0$ 向内分级，只取 $d\ge\sqrt{s r_k}$。级数 $m\ge c_1\log M$。按[定向时间试验](../shield/cone.md#直接迭代)，对全部这些 $Y_d'$，
$$
    \mathbb P_C\left\{\sum_d T_{Y_d'}/m_d\le c_2 m\right\}
                    \le e^{-c_3m}.
$$
这里 $\mathbb P_C$ 是 $\mathbb M_i$ 在 $b\in C$ 时给定入盒记录的概率，活动端的公共因子约去。改成五倍平移的说明见所引[无纪录试验](../sectorstep/uniform.md)。特别 $c_1,c_2,c_3$ 在选择 $\eta,\tau,\delta_0$ 以前已固定。每个 $y\in Y_d'$ 都有 $e_C\cdot(y-b)\ge (5/\sqrt3-\sqrt3)d$，距离至多 $7d$。对 $\mathsf P_k$ 用[换端 (2)](transfer.md#估计式)，放大到允许此几何的锥，$P(h)\lesssim1$。只计 $b\in C$ 时有
$$
      \int_{\{b\in C\}}\mathbf1_{D_k(b)}\,T_{Y_d'}/m_d\,d\mathbb M_i
                        \lesssim_{\delta_0} k^2 M^{-1/2}.
$$
由 $E_D$ 对实际主层子胞蕴含 $D_k(b)$，得到首式所需上界
$$
              M^{-a}+e^{-c_3m}+C_{\delta_0} k^2 M^{-1/2}.
$$
取 $\nu<\min(1/4,c_1c_3/2)$，$M$ 最后取得足够大即可。这里无需把终点先验扩展到 $\mathsf P_k$ 中 $C$ 以外的部分。

## 有内向增长的主层

令 $0<\xi<\tau/10$，取[锥内时间势](cone.md)的 $V,c$，此时允许把 $c$ 减小。选 $\delta_0$ 使[标记换端](transfer.md#在标记处换端)同时对该 $c$ 以及上节几何成立。固定 $M$ 后在所有满足第二式条件的内部主层取极限，允许对 $i,n-i\to\infty$ 的任意一列取子列，使
$$
          b_j^*=\lim\sqrt{X_{r_j}/X_s},\qquad p_j^*=\lim\mathsf P_j
                                          \quad(0\le j\le k)
$$
及归一磁核、二荷核和所需测度都收敛。由[滑动红外](../../infrared/scale.md)，
$$
          b_j^*\gtrsim2^{-j},\qquad
            b_h^*/b_j^*\lesssim 2^{j-h}\quad(0\le h\le j).
                                                                    \tag{2}
$$
所有常数与 $k$ 无关。取 $l_0=\lceil \xi k\rceil$，可要求 $l_0$ 比 $j_0$ 及[换端](transfer.md)所需的固定层差都大。对 $j>l_0+3$ 只在 $2^{l_0}r_j\le d\le s$ 加锥势。对 $j$ 的辅助事件用
$\mathbf1_{D_j}\le e^{-T(v)}+\mathbf1_{D_j}T(v)$。第一项用[有限锥势 (1)](cone.md)，允许 $b\in C_j$，其证明只须取一个固定光滑窗在整个 $C+Q_s$ 上至少为一。第二项逐档用[标记换端 (2)](transfer.md#估计式)，$d$ 对应的 $h$ 满足 $r_h\asymp d$、$h\le j-l_0$，每个 $h$ 只收固定多个 $d$。于是任一固定 $p>1$ 下，
$$
  p_j^*\le C_\xi 2^{\xi j}2^{l_0} b_j^*
       + C_{p,\xi,\delta_0} k^2
           \sum_{0\le h\le j-l_0} 2^{h-j}(p_h^*)^{1-1/p}.          \tag{3}
$$
第一项用了 (2)。$j\le l_0+3$ 时直接由 $p_j^*\lesssim1$ 和 (2) 得到相同第一项的上界，允许增大 $C_\xi$。

取 $p>2/\xi^2$。令 $Y_j=C' 2^{l_0} 2^{\xi j} b_j^*$，$C'$ 足够大使 (3) 第一项至多 $Y_j/2$。用 $Y_h\gtrsim M^{-1}$ 及
$$
           2^{h-j}Y_h/Y_j\lesssim 2^{-\xi(j-h)},
$$
若此前已有 $p_h^*\le Y_h$，则 (3) 第二项至多为
$$
                C_{p,\xi,\delta_0} k^2 M^{1/p}2^{-\xi l_0}Y_j
                                     \le Y_j/2
$$
于 $M$ 充分大。归纳至 $k$，得到
$$
                       p_k^*\le C' 2^{l_0} M^\xi b_k^*.
$$
由 (2)，预留的 $M^{-a}\lesssim M^{\tau/2} b_k^*$。代回[原质量上界 (1)](transfer.md#较宽的入盒事件)，得到比 (1) 第二式严格小的上极限，故对固定 $M$ 的全部充分深、且所余层数充分大的合格主层均有 (1)。这里多留的 $l_0$ 层是为了同时支付法向密度的 $k^2$ 和 Hölder 的损失。没有把只能先固定倍率再用的连续时钟公式逐个应用于趋零的格距比例。
