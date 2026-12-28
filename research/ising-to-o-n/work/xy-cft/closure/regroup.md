# 一次局部合并使两种测量能共用整份剩余权

**原格推导，待复核。** C133 取 [C122](residue.md#结论) 的 $1-r_v$。为把 [C131](beta.md#结论) 的同一份三次坐标放入正环带测量，还需把二次中的小项在自由壁也压至严格高于二阶。本页只在字母层作一次局部合并，沿用 [C126](leg.md#参数和两种余量) 的 $\alpha,\beta,\delta,\kappa$。正环带的额外指数按 [C117](cost.md#留出的正幂) 的顺序选好。本文的 $\xi$ 可在所用高截止和精度以后再取小。

## 两种尺度的代表

令 $b_0=d^{\gamma+1/4}$，称 $|r_i|>b_0$ 为入选。按最大模间距不超过 $l=\lceil d^{-4\xi}\rceil$ 给入选位置连边。对直径不超过 $K_0 l$ 的分量 $C$，以新的一份独立连续均匀数的最小位置 $v$ 作代表，令
$$
               1-\widehat r_v=\prod_{i\in C}(1-r_i),
                  \qquad \widehat r_{i\ne v}=0\quad(i\in C).
$$
过大分量的入选位置均置 $\widehat r_i=0$。未入选位置原样 $\widehat r_i=r_i$。记 $\widehat A_i$ 为仅保留入选位置的 $\widehat r_i$。注意合并后的新幅度即使变小仍放在 $\widehat A_i$ 中。取 $K_0$ 足够大而固定，按 [C123](remnant.md#指定位置的壁费用) 的记号有
$$
 \boxed{\begin{aligned}
    -C d^{\tau/3}\le\widehat r_i\le1,\quad
      &|\widehat r_i-\widehat A_i|\le b_0,\quad
          \operatorname{supp}\widehat r_i\subset i+B_{d^{-5\xi}},\\
    P|\widehat r_i|&\le C d^{2\gamma-\epsilon},\qquad
          m(|\widehat r_i|)\le C d^{\gamma-\epsilon},\\
    m\left(\prod_{j=1}^k|\widehat A_{i_j}|\right)
               &\le C_k d^{k(\gamma-\epsilon)}
                                \qquad(i_j\text{ 互异}).
 \end{aligned}}                                                       \tag{1}
$$
$\epsilon$ 可任意预定充分小，按它另取上游更小的损失。要求 $m$ 所在的计费壁有余量放下以每处为心、半宽 $d^{-10\xi}$ 的盒。在半宽不超过 $C d^{-\beta}$ 的所用区域内，出现过大分量的概率及有余量的壁费用可预留为 $d^B$，$B$ 任意预定。

确实入选事件只读 $d^{-\xi}$ 以内，真概率至多 $d^{\gamma-1/4-\epsilon}$。在半宽 $l/100$ 的壁用[真实二阶起步](../equator/remainder.md#一枚外部乘子)，费用至多 $C d^{1/3}$。过大分量碰到某个位置时，从该位置起可沿路在半宽 $2K_0 l$ 内取至少 $\lfloor K_0/10\rfloor$ 个相距大于 $l$ 的入选位置。给这些位置同时切盒，枚举至多 $O(d^{-3\beta})$ 个首位及每步 $C_{K_0}d^{-12\xi}$ 种候选。先取 $K_0$ 再取 $\xi$，即得任意预定幂。辨别是否过大也只用固定倍 $l$ 邻域。

合格分量最多有 $C d^{-12\xi}$ 枚位置，总正增量至多 $C d^{\tau/2-12\xi}$，故 $|\widehat r_v|\le C\sum_{i\in C}|r_i|$。枚举候选及用单点估计得 (1) 前两行。对于互异位置的非零 $\widehat A$，它们来自不同分量。对每个挑一枚原处 $i$ 付 $|r_i|$，这些原处两两相距大于 $l$。于是每枚 $|r_i|$ 都能在 $l/100$ 壁付 $C d^{\gamma-\epsilon/4}$，再同时切盒并枚举候选即得第三行。没有要求同一分量内各个入选的幅度满一份半阶。

## 仍能读形式磁矩

[C122 (1)](residue.md#结论) 对 $\widehat r_v$ 也成立，只需将外权 $B$ 换为另一份。确实从该页已经得到的 $I'=B_{\lfloor3D/4\rfloor}$ 版本开始。舍去所述过大分量，所有代表位于 $I=B_{\lfloor D/3\rfloor}$ 的分量全在 $I'$ 内，因此逐值有
$$
          \prod_{I'}(1-r_i)=
                \prod_I(1-\widehat r_v)\ \prod_{i\in J'}(1-r_i).
$$
$J'$ 取尚未归入左面新权的其它位置。最后一个乘积只读 $B_{D/5}$ 外，按各位置的局部验收定义即可，在全部样本上都有共同上界。与一的真一阶距离至多 $C\sum_{I'}P|r_i|$。因最初的 $B'_0$ 不读这批新选位数，给 $B_{D/2}\setminus B_{D/5}$ 的字母及两份私有数作条件平均，完全按 [C122 外圈](residue.md#外圈也只付残差) 得所需结论。整盒读数没有反除任何一个可能为零的权。

[C123 (2)](remnant.md#指定位置的壁费用) 在此甚至可用 $m$ 读取。展开到二次，二次及三次凡含一枚 $\widehat r_i-\widehat A_i$ 的项，一枚付 $b_0$，另一枚按 (1) 用 $m$。三枚入选的也按 (1)。其后子积有共同上盖，体积损失至多 $C d^{-9\beta}$，故有 $O(d^{2\gamma+1/8})$。给不超过 $C d^{-\beta}$ 的任一位置集 $I_0$ 及 $0\le c_i\le1$，同样的证明给
$$
 m\left(\left|\prod_{I_0}(1-c_i\widehat r_i)-1
       +\sum_{I_0}c_i\widehat r_i
       -\tfrac12\sum_{i\ne j\in I_0}c_i c_j\widehat A_i\widehat A_j\right|\right)
                       \le C d^{2\gamma+1/8}.                      \tag{2}
$$

## 仍能读正向测量

令 $D_0=\lfloor d^{-\alpha-2y}\rfloor$，$U_J,\mathcal L_t,\varphi,\psi$ 如 [C114](mark.md#恢复少量磁腿)。$y$ 为正环带所用小幂，$R_J/D_0\to\infty$。在所问真壁上有
$$
               m_{R_J}\left(U_J
                      \prod_{B_{2D_0}}(1-\widehat r_v)\right)
                                                       \le C d^B    \tag{3}
$$
对任意预定大 $B$，各上游精度预先取足够高。事实上没有过大分量时，左侧乘积中含有原来 $B_{D_0}$ 的所有 $1-r_i$，还多一些有共同上界的因子，其整体也有共同上界。按 [C123 (4)](remnant.md#同方向)，非负性即给 (3)。过大分量已另在末壁预付。正环带与所选字母位置可共享真角。

故 [C123 (3)、(6)](remnant.md#同方向) 对 $\widehat r,\widehat A$ 原样成立。具体地用 (3) 展开到一次，按 (2) 和 (1) 估计二次，给该页 (5) 的位置范围 $B_{2D_0}$。取极限时固定环内总在这个范围，后段仍有几何上盖，常数二不影响首项。对 $s^3\widehat r_0$ 的负部用 $C d^{\tau/3}$ 的逐值上盖和 (1) 的真一阶，给实际二阶起步 $C d^{\gamma+\tau/6-\epsilon}$，故取绝对值的单点壁估计也不变。这样 [C126–131](beta.md#结论) 整套结论均对新权成立，其中 C127 截断大项个数时可改为数入选处，其联合估计按首节的间距证明，或直接用 $\sum |\widehat A_i|$ 的高次矩尾。具体给任意 $L_0$ 枚实际代表，原入选概率在 $l/100$ 壁给 $C d^{1/3}$，相距大于 $l$，故 $L_0$ 足够大时可在任何所需外区域单独丢弃这批计数过大的样本。

更精确地，
$$
 \boxed{\quad
      r_O^+(t)=\mathcal L_t\left[
          \widehat U_J\left(\sum_v\varphi_v\widehat r_v-
                 \tfrac12\sum_{v\ne u}\psi_{vu}\widehat A_v\widehat A_u
                                    \right)\right]+O_\star .
           \quad}                                                  \tag{4}
$$
此处 $\widehat U_J$ 是 C114 原来的小壁版本，预测半宽改成 $p d^{-10\xi}$。用
$$
     \mathcal W=\prod_v(1-\varphi_v\widehat r_v)
       +\tfrac12\sum_{v\ne u}
              (\psi_{vu}-\varphi_v\varphi_u)\widehat A_v\widehat A_u
                              \prod_{i\ne v,u}(1-\varphi_i\widehat r_i).
$$
修正的两处都在 $R_J/200$ 外，故 $|\mathcal W|\le C(1+R_J^6)\prod_{B_{2D_0}}(1-\widehat r_i)$。一次和二次截断的绝对误差在末壁为 $O(d^{2\gamma+1/8})$，主乘积用 (2)，修正项减去其二次项后按三个互异位置的同一证明即可。由 (3)，先得到 (4) 中用原 $U_J$ 的版本。改成小壁时仍只有至多两枚预测差能遇到一次、二次项，其余按各自旧壁预测为零。对至多两处改动的每个分支用 [C114 的正下盖](mark.md#恢复少量磁腿) 及 (3) 处理 $\mathcal W$，对截断误差乘 $C_F d^{-2(\alpha+3y)}$ 及最后的 $K^{4J}$ 仍有严格余量。第一位置平均及第二位置的相对格位也不变。这证明 (4)。
