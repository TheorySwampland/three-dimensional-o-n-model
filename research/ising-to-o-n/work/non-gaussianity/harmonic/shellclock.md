# 正二荷比下弱桥的每份报告都没有奇异余时

**研究推导，待复核。** 采用[末图响应的空间等式](clockrow.md#结论)的三维最近邻零场球面、三四分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂、旧桥以后的有效当前图 $q$、$d_s=b_s/g_s\to d>0$。弱桥 $\nu=\mu^q_{W,f}$ 从任意非负端到固定非负光滑窗，$V_q(W,f)=1$。$K\Subset\{f>0\}$ 是固定内紧盒，$p$ 是整条弱桥的末图，$m=s^3 b_s$。

## 结论

取不预读终点及剩余停留的任意真实停法 $\sigma$，按这份报告选择 $D_s\subset sK$，未停或已结束时取空。用 $B_j^p(f,f)=\langle z_j^2\bar z_f^2\rangle_p/2$ 表末图另开普通桥的一次原始占时。$T_j^{>\sigma}$ 为本桥报告以后的原始占时。则
$$
 \boxed{\qquad
      \eta_s:=\mathbb E_\nu\frac1m\sum_{j\in D_s}B_j^p(f,f)\to0
       \quad\Longrightarrow\quad
             \mathbb E_\nu\left(\frac1m\sum_{j\in D_s}
                         T_j^{>\sigma}\right)^k\to0
                           \quad(1\le k<\infty).
 \qquad}                                                           \tag{1}
$$
特别得到[一访绝对连续性 (6)](../frame/column.md#尚未消去的量)。该结论对选定旧图后的弱端一致，不要求弱端与 $K$ 有宏观间隙。

## 从位置恢复响应的时间

时间除以 $m$，以 $t$ 表示。只累加 $I_t/s\in K$ 的时间，将其线性归一到 $[0,1]$，记此钟值为 $u(t)$。保留两份时间位置测度
$$
   \Lambda_s=\int_{I_t/s\in K}\delta_{(u(t),I_t/s)}\,dt,\quad
   \mathcal T_s=\int_{I_t/s\in K}\delta_{(u(t),I_t/s)}\,r_t\,dt,
   \qquad r_t=V_p(I_t,f)/e,\quad e=b_s/\sqrt{g_s}.
$$
总时间为零时两份都取零。它们的空间边缘分别为 $L_s,\mathcal R_s$。由[响应高矩 (3)](../fock/shroud.md#响应的各阶时间总和)及[占时高矩](../frame/restart.md#多添普通桥)可取共同弱聚点，以下省掉极限量的下标。空间等式给 $\mathcal R=\lambda p_f L$，$p_f=G*f$，$\lambda=c_3/(d c_2)>0$。要证明更强的
$$
          \boxed{\quad \mathcal T(du,dx)
                           =\lambda p_f(x)\Lambda(du,dx) .\quad}    \tag{2}
$$
空间等式本身不保证 (2)，因为 $\mathcal T_s$ 的逐时密度可大。

取 $i,j,k\in sK$，其中 $k$ 的第一坐标与另两处各相距至少 $\delta s$，$i,j$ 间不设间隙。用 $T_{i\to k\to j}$ 计三刀按此顺序的原始时间积分。则
$$
 \begin{aligned}
 &\frac{\mathbb E_\nu[
     (T_{i\to k\to j}+T_{j\to k\to i}) V_p(i,f)]}{g_s^{7/2}}\\
 &\hspace{12mm}\le 2\langle S_i^3 S_j^2\bar S_k^2
                                         \bar S_W\bar S_f^2\rangle_q
      \ \lesssim_\delta\ h_s(i)+h_s(j),\qquad
                          S_i=z_i/\sqrt{g_s}.                      \tag{3}
 \end{aligned}
$$
分别指定 $W\to i\to k\to j\to f$ 或 $W\to j\to k\to i\to f$，在末图另读 $i\to f$。每种都可按[真实时间切口](../traceaxis/active.md#普通链的绝对时间)放入所列平面词，$i,j$ 同号，故无 $ij$ 短边。$W$ 只接 $i$ 或 $j$；其余各边要么接分离的 $k$，要么接普通窗 $f$，用[逐对剥取](../larger/ordinary.md#背景与普通响应)即得。左侧换成定标时间位置的格胞密度还只付 $d_s^{-4}$。

按[由小壳读出时间 (7)](../fock/clockmap.md#空间恢复时间)取壳核 $k_{r_l}$，有 $\sum_l\|k_{r_l}\|_1<\infty$。对 $\Lambda$ 几乎每个 $(u,x)$，下列只由空间位置和样本决定的时间测度沿 $n=2^j$ 收敛，
$$
       \frac1n\sum_{l=1}^n\int k_{r_l}(y-x)\Lambda(dv,dy)
                                   \ \longrightarrow\ 2\delta_u(dv).
                                                                    \tag{4}
$$
下面证明对 $\mathcal T$ 几乎每个 $(u,x)$ 也如此。

由 $\mathcal R=\lambda p_f L$，(4) 左侧的总量在 $\mathcal T$ 几乎处处趋二。取两段有正间隙的有理开区间 $J,J'$（相对于 $[0,1]$），中间固定一非空开区间 $B$。以 $\mathcal T(du,dx)$ 在 $J$ 取第一枚，以 $\Lambda(dv,dy)$ 在 $J'$ 取第二枚，在 $B$ 另以 $\Lambda$ 选一枚锚点 $z$，限 $|z_1-x_1|,|z_1-y_1|>\delta$。在此限制下乘 $k_{r_l}(y-x)$ 后，三枚质量的期望至多为 $C_\delta\|k_{r_l}\|_1$。确实对每个固定 $l$ 在格点用 (3)，$h_s$ 有统一的一次积分界，另一近点直接积壳核。开条件用非负连续逼近取限，不要求 $\mathcal T$ 的时间边缘已经无原子。

对 $l$ 求和，逐样本积分有限。非零时间路在 $B$ 的 $\Lambda$ 质量为 $|B|L(K)>0$，其第一坐标边缘无原子，故给出 $x$ 后可取某个有理 $\delta>0$ 使 $|z_1-x_1|>2\delta$ 的锚点有正质量。所有充分小的壳上自然有 $|z_1-y_1|>\delta$。于是对 $\mathcal T$ 几乎每个 $u\in J$ 及对应的 $x$，
$$
                  \sum_l\int_{v\in J'} k_{r_l}(y-x)
                                             \Lambda(dv,dy)<\infty .
$$
取所有有理选择及 (4) 的总量结论，得到 $\mathcal T$ 几乎处处的 (4)。取其极限的一阶时间矩除以二，即得只由 $x$ 和样本决定的共同钟值。两份测度有同一个时间图，故空间边缘等式给出 (2)。

## 任意报告选集

在同一聚点另保留 $\sigma$ 已经过的盒内钟值 $\tau_s$，以及
$$
              M_s(dv)=\int_{t>\sigma,\ I_t\in D_s}
                                      \delta_{u(t)}(dv)\,dt .
$$
未报告时 $\tau_s=1$。记极限为 $\tau,M$，有 $0\le M(dv)\le L(K)\,dv$ 且支于 $[\tau,1]$。设 $\eta_s\to0$，由[奇异余时以前的响应总量 (1)](../fock/shroud.md#不截断接点的响应)有
$$
      \mathbb E_\nu\int M_s(dv)\!
                    \int_{\tau_s<u<v}\mathcal T_s(du,dx)\to0 .
$$
格点上只在 $K$ 内计两份时间，严格钟序与实际次序在积分中等价。取限中的开条件给
$$
       0=\mathbb E\!\int M(dv)\int_{\tau<u<v}\mathcal T(du,dx)
            \ \ge\ \lambda\min_K p_f\,
                         \mathbb E\!\left[L(K)\int(v-\tau)M(dv)\right]
            \ \ge\ \tfrac12\lambda\min_K p_f\,\mathbb E M(1)^2 .
$$
用到 (2) 及 $\Lambda$ 的时间边缘 $L(K)\,du$。最后一步将密度至多 $L(K)$ 的质量紧贴 $\tau$ 放置即得。故每个聚点 $M=0$，再用总时间高矩得到 (1)。

## 有序标记

由[一访换端到全部阶 (5)–(7)](../frame/column.md#尚未消去的量)，在内区读取任意固定 $j\ge1$ 枚依次时间位置和真实终点 $z$，均值极限为
$$
    2^{-j/2}h(x_1)\prod_{\ell=1}^{j-1}G(x_\ell-x_{\ell+1})
                G(x_j-z)f(z)\,d\mathbf x\,dz .
$$
这也使[分量数这一阶](../duplicate/finalmark.md#分量数这一阶)的共同差 $\delta$ 为零，且[常规时间](../duplicate/lastclock.md#结论)的 $H$ 几乎必然发生。结论依赖正二荷比。若 $d_s\to0$，(3) 中的 $d_s^{-4}$ 和高次标签的规范均须另行处理。
