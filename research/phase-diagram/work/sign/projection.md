# 任意固定分量数的冻结平面磁化传给冻结符号

**研究推导，待复核。** 有限零场单位球面铁磁，$N\ge2$ 固定。先读固定两轴 $X,Y$ 的平面长度 $v_i$，再读 $r_i=|X_i|/v_i$，$v_i=0$ 时单位角另取均匀先验。若原边强为 $K_{ij}$，给定 $v$ 的单位角是 $J_{ij}=K_{ij}v_i v_j$ 的零场 XY。设 $\max_i\sum_j K_{ij}\le B$。本页全程允许给定任意 $v$，包括在此后再选取非负场表 $h$。

写 $M_i^v(h)$ 为该 XY 图施加 $\sum_j h_j X_j$ 后的 $X_i$ 均值，包含平面长度。记 $\widehat M_i^v(t,h)$ 为先用零场平面条件律确定 $r$，另抽边强 $tJ_{ij}r_i r_j$、场 $h_j v_j r_j$ 的 Ising，求 $v_i r_i\sigma_i$ 的均值再对 $r$ 平均。边参数 $t$ 是倍数。

## 结论

对每个点、$0<s\le1$ 和每份 $v,h$，
$$
   \boxed{\qquad
       \widehat M_i^v(1,h)\le M_i^v(h)
                              \le \frac{C}{s}\widehat M_i^v(1+s,2h).
             \qquad}                                                \tag{1}
$$
在相同时钟中也有[早期簇容量](field.md)的版本。令 $G_v(x,y)$ 为给定 $v$ 的原零场单位角余弦的二点乘积均值，即 $\langle X_x X_y\rangle_v/(v_x v_y)$，零半径处用前述单位角。定义
$$
   b_j=\begin{cases} M_j^v(h)/v_j &v_j>0,\\0&v_j=0,\end{cases}
      \quad U_v(F,b)=\sup_{f\ge0,\ \operatorname{supp} f\subset F}
                          \frac{\sum_j f_j b_j}{\sqrt{G_v(f,f)}} ,
$$
只取分母非零的表，空集取零。用[任意边强的时钟](curvature.md)，$A=C_i^a$ 是早期点簇。对 $a\ge0$、$0<s\le1$ 和 $a+s\le1$，
$$
   \boxed{\qquad
      \widehat M_i^v(1+a+s,2h)
                \ge c s^2 v_i\,\mathbb E_v\min(1,U_v(A,b)).
            \qquad}                                                 \tag{2}
$$
常数只读 $B$。$\mathbb E_v$ 指给定平面表后抽原符号图和早期喷洒。

在三维最近邻零磁化点，沿用[冻结压强](../resample/box.md#冻结压强的统一逼近)中上标一和二的记法。对 $0<s\le1$，
$$
   P^{(1)}_\beta(\beta,h)
       \le P^{(2)}_\beta(\beta,h)
       \le \frac{C_\beta}{s} P^{(1)}_\beta(\beta+s,2h).              \tag{3}
$$
这是同一原零场记录上的比较。右端只把符号边升温差，场加倍，未改变真实球面抽表温度。$G_v$ 是给定平面长度的核，(2) 未在 $U_v$ 内把它换成全格平均核。

## 单次时钟保留所有边强

在固定 $v$ 的 XY 图中暂用 $X_i',Y_i'$ 表示单位角分量。令 $B_h$ 为一份独立标记，各点概率 $1-e^{-2h_i v_i}$，取
$$
           q_i(t)=\Pr_v(C_i^t\cap B_h\ne\varnothing).
$$
这里 $C^t$ 使用 $J_{ij} r_i r_j$ 速率，仍保留原开闭。对任意确定集 $D$，写 $m_i(D)$ 为在 $D$ 上钉 $Y'+$ 时的 $Y_i'$ 均值。则
$$
         q'_i(t)\ge c\,\mathbb E_v[
            \mathbf1_{\{i\notin T\}} m_i(T)],\qquad T=C_{B_h}^t,
                             \quad 0\le t\le1 .                     \tag{4}
$$
给出带权核对。对 $U=T^c$，给定 $T$ 及外部记录后，按[单次喷洒公式 (4)–(6)](../resample/spray.md#从外向内揭示)及[带边强的揭示](curvature.md#在两次导数中保留弱边)，内部半径支配
$$
            \lambda\ \propto\ \exp\left\{
                    \sum_{jk\subset U}J_{jk}\,s_j'\cdot s_k'
                   +\sum_{k\in U}d_k [Y_k'-(1+t)|X_k'|]\right\},
                    \quad d_k=\sum_{j\in T} J_{jk}.
$$
同时对所有开闭给定后，单点 $r_j$ 的条件均值仍一致离零。故 $i\notin T$ 时，进入 $T$ 的时钟速率和在取平均后，至少贡献
$$
      c\sum_{k\in U}d_k\,
                   \lambda[r_k\mathbf1_{\{i\leftrightarrow k\}}],
$$
连通只用 $U$ 内原图。补 $r_j$ 是对只读已达集和开闭的测试先将外点 $r_j$ 平均掉，再在给定外半径时比较余图。未对已固定的任一很小半径设下界。共同转动给
$$
   m_i(T)\le\lambda Y_i'
       =\sum_{k\in U}d_k\lambda\left[
          X_i'(X_k'+(1+t)\operatorname{sgn}(X_k')Y_k')\right].
$$
首个不等号因负绝对值势将 $X'$ 半径压低。末项给定开闭和半径只在 $i,k$ 同簇时有贡献，再按有界单点密度补回 $r_k$，只付常数，得 (4)。

由[独立钉扎](../resample/pin.md#独立钉扎支配真场)，$\mathbb E m_i(B_h)\ge b_i$。又 $m_i(T)\ge m_i(B_h)$，故 (4) 给 $q_i(s)\ge c s b_i$。冻结图上增加 $sJ_{ij}r_i r_j$ 的 FK 支配同一表的喷洒，新增场边开率至少为 $1-e^{-2h_jv_j r_j}$。按[振幅补回](../resample/pin.md#补回外场上的真实半径)，
$$
                      \widehat M_i^v(1+s,2h)\ge c v_i q_i(s).
$$
因此 (1) 右半成立。左半用真实平面图加场时，半径按单调的符号配分比改权，由格条件即可。

## 已经到达的一组起点

给定 $A$，选 $G_v(f,f)\le1$ 的非负表，支在 $A$。再给定标记 $B_h$ 及其时刻 $a$ 可达集。在两侧未相遇时，用[逐表两次时钟](curvature.md#定理)，未达概率至多 $e^{-c s^2 I_J(A,B_h)}$。在这张确定的 XY 图中，[小场后验三阶与硬钉](field.md#从正交方向读硬钉的代价)的证明用 $h_jv_j$ 作点场表，$G_v$ 作单位角核，仍给出
$$
 \begin{aligned}
    I_J(A,B_h)&\ge c\sum_i f_i m_i(B_h)
                         \qquad(A\cap B_h=\varnothing),\\
    \mathbb E_{B_h}\min\left(1,\sum_i f_i m_i(B_h)\right)
                &\ge c\min\left(1,\sum_i f_i b_i\right).
 \end{aligned}
$$
事实上后验三阶只用非负场、单向系数及 $G_v$ 对纵向方差的上界。已经相遇时概率取一。取上确界得到 $q_i(a+s)\ge c s^2\mathbb E_v\min(1,U_v(A,b))$，再补振幅即证 (2)。

## 冻结压强

在有限周期上取 $h_j=h$。对 (1) 先按 $i$ 平均再积分场强，得到 (3) 的有限图版本，代入的时长是 $s/\beta$。若 $s/\beta>1$，可先使用时长一，再用条件 FK 单调性并放大 $C_\beta$。取周期极限时，先对两种冻结图都切成固定边长的自由小盒。每点误差至多是盒长倒数的常数倍。小盒读数只看有限记录，按[有限盒逼近](../resample/box.md#冻结压强的统一逼近)即可取到 (3)。这里只用原零场平移不变态的识别，没有使用任意边界条件下的唯一性。
