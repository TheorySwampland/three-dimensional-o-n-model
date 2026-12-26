# 双副本开迹的折线长度与严格超一次增长

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。用[双副本首中](first.md)的
$$
       X_l=\sum_{u\in Q_l}G(0,u),\qquad
       a_l=X_l/l^3,\quad A_l=X_l/l,\quad g_l=G(0,l e_1).
$$
盒 $Q_l$ 取最大范数。下文的弦长取**欧氏范数**。只取满足 $g_{2R}\ge c_0 a_R$ 的二进母半径 $R$，$c_0>0$ 固定。选充分大的固定整数 $D=D(c_0)$，在 $Q_{DR}$ 取有限自由图，令
$$
                        x=-R e_1,\qquad y=R e_1 .
$$
抽[有源 $x-y$ 流与真空流](../../ising-i/trace.md)，同向叠加并逐点均匀配对入出半边，用真有源配分归一为概率。其开迹
$$
                     \gamma_0=x,\ldots,\gamma_N=y
$$
每走一条有编号边副本算一步。点可重复。向负整数以 $x$ 延伸，向 $N$ 之后以 $y$ 延伸。

对实数 $m\ge1$ 取独立正整数 $T$，$\Pr(T=k)=m^{-1}(1-m^{-1})^{k-1}$，均值为 $m$。定义
$$
                   L_R(m)=\frac1m E\sum_{i\in\mathbb Z}
                                     |\gamma_{i+T}-\gamma_i|.
$$
两端延伸只使望远镜求和没有端点误差。仍有 $L_R(1)=EN$。

## 结果

任取二进 $1\le l\le R$，写
$$
                A=\max_{l\le s\le R,\ s\ {\rm 二进}}A_s .
                                                                    \tag{1}
$$
则有
$$
  \boxed{\quad
     L_R(X_l)\ \ge\ c\,\frac{X_R}{A}
                          \big(1+\log(R/l)\big)^{1/4}.
        \quad}                                                       \tag{2}
$$
常数只依赖 $c_0,D$ 及模型。若 $A_l\gtrsim A$，则这给出 $E\sum_i|\gamma_{i+T}-\gamma_i|\gtrsim l X_R (1+\log(R/l))^{1/4}$，其中 $T$ 取均值 $X_l$。若 $A_R\gtrsim A$，(2) 的右侧至少有 $R(1+\log(R/l))^{1/4}$ 的量级。

因此下面是[严格超一次相对增长](first.md#一项有向比较)的一个充分条件，尚未在真实模型证明。取 $c_0$ 使[右方极小值](first.md#同一盒上的两次试验)全部合格。对每个固定 $K\ge2$，只在这些极小值 $R$ 及 $A_l\ge A/K$ 的二进 $l\le R$ 上，若取均值 $X_l$ 的几何步长时有
$$
       \boxed{\qquad
          E\sum_{i\in\mathbb Z}|\gamma_{i+T}-\gamma_i|
                           \le C l X_R\, \omega(R/l),
            \qquad \omega(t)=o\big((\log t)^{1/4}\big),
            \qquad}                                                  \tag{3}
$$
则存在 $\delta>0$ 使 $X_l/X_R\lesssim(l/R)^{1+\delta}$ 对全部整数 $1\le l\le R$ 成立。
这里 $C,\omega$ 都允许依赖 $K$。这个判据只用对应步长下位移的一阶平均，不用最快的区段或最大位移的高次矩。

确实 (2)–(3) 使这些半径对有 $R/l\le C_K$。对任意二进 $r$，取 $R\ge r$ 使 $A_R$ 在其后所有二进半径（从 $r$ 算起）上最小，由[全部半径下界](../growth.md)这样的 $R$ 存在。先取 $l$ 为 $R$ 的历史最大位置，用 $K=2$，可知
$$
       \max_{j\le r} A_j\le A_l\le(R/l)A_R\le C_2 A_r
$$
这里和下段只读二进尺度。因此在任一右方极小值 $R$ 上，若 $A_j\ge A_R/2$，则 $A_j$ 至少为区间 $[j,R]$ 内最大值的 $1/(2C_2)$。用 $K=2C_2$，可知当 $j<R/C_{2C_2}$ 时，必有 $A_j<A_R/2$。再对一般 $r$ 按上述办法选 $R$，即得在固定倍率上 $A_{2^{-k}r}< A_r/2$，只需 $2^k>C_{2C_2}$ 且下标至少一。迭代并用 $X_r$ 的单调性补齐整数，得证。

## 暂停与三处有序访问

记 $B=Q_{\lfloor R/4\rfloor}$，$B'=Q_{\lfloor R/2\rfloor}$，$N_u$ 为开迹中点 $u$ 的出现次数，不含两端延伸。取 $D$ 足够大，使有限盒二点 $G_D(x,u),G_D(y,u)$ 在 $B'$ 上及 $G_D(x,y)$ 都与 $a_R$ 一致可比。事实上全格上由 $g_{2R}\ge c_0 a_R$、[轴向对数凸和坐标压缩](../../infrared/scale.md)，固定倍数轴距均有下界。移到自由盒只须舍去真的单份普通桥中碰到远侧面的路径，其余每条权重不减，见[单面触及](../drift/image.md)及[步列权](../../large-charge/twotrail.md#一条和两条开迹的权)。六面代价合计 $O(a_R/D)$，由滑动红外。上界由 Ginibre。

以下使用两类统计。先有
$$
 \begin{aligned}
       E\sum_{u\in B}N_u&\ge c_* X_R,\\
       E[N_uN_v]&\le C a_R G(u,v)
                        &&(u,v\in B').
 \end{aligned}                                                       \tag{4}
$$
第一式只计访问指标，由[单访](../../ising-i/trace.md#单访)每个点概率为 $G_D(x,u)G_D(y,u)/G_D(x,y)$。第二式需允许多次访问。更一般，对两两不同的 $u,v,w\in B'$，有
$$
   E\#\{i<j<k:\ \gamma_i=u,\ \gamma_j=v,\ \gamma_k=w\}
                 \le C a_R\big(G(u,v)+G(v,w)\big)^2 .              \tag{5}
$$

具体地，沿用[指定切口的翻转](../../large-charge/differenceend.md#有限图上的翻转计数)，只翻和方向，差方向固定。两次不同点访问按先 $u$ 后 $v$ 计，翻转 $u$ 到 $v$ 的段，物理源变成 $x-y-u+v$ 和 $-u+v$。每个切口给两枚有编号外腿，能唯一找回指定段并恢复其余配对。切口半度的阶乘变化至多付各点新半度的一次因子。在固定个数的外腿下，由[单点重数界](../../large-charge/twotrail.md)可将这些因子按有源概率平均，代价绝对有界。复 Wick 给第一份矩至多 $C(a_R G(u,v)+a_R^2)$，这里 $G(u,v)\gtrsim a_R$。除以 $G_D(x,y)$，再交换两点，得 (4) 次式。若 $u=v$，先计一次指定访问，翻转 $u$ 至 $y$ 的尾段，得到两份源 $x-u,y-u$。多出的一次访问计数至多为 $u$ 处半度，仍有上述有源重数界，便得 $C a_R$。

对 (5)，同时翻转 $u$ 到 $v$ 的段和 $w$ 到 $y$ 的尾段。$y$ 处原负端直接改正，$u,v,w$ 处各添两枚有编号外腿。新两份物理源为
$$
                 x-u+v-w,\qquad y-u+v-w .
$$
按编号找回两段，再恢复三个切口，故任一原有序三次访问均已计入。每份矩由复 Wick 至多为 $C a_R(G(u,v)+G(v,w))$。同样支付三个半度并除以 $G_D(x,y)$，得到 (5)。此处可与[切开多枚标记](../../switch/visit/mark.md)比较。

## 几何步长下的三角亏损

固定 $m\ge1$，令 $T,U$ 为均值 $m$ 的两枚独立几何步长，与路径独立。写
$$
   d_i=\gamma_{i+T}-\gamma_i,\qquad
   e_i=\gamma_{i+T+U}-\gamma_{i+T},\qquad
   D_i=|d_i|+|e_i|-|d_i+e_i| .
$$
有
$$
       L_R(m)-L_R(2m)
                   \ge \frac{1}{8m}\,E\sum_i D_i .                  \tag{6}
$$
确实取均值二的正几何数 $K'$，相加 $K'$ 枚独立的均值 $m$ 几何步长，得到均值 $2m$ 的几何步长，由概率母函数直接验证。展开 (6) 左侧，正是这 $K'$ 支连续位移的总三角亏损按 $2m$ 除。每段前的时间平移在全整数求和中不改变总和。只保留 $K'=2$，其概率为 $1/4$，便得 (6)。

记
$$
         M=\frac{A L_R(X_l)}{X_R}\ge2,\qquad
         m=2^j X_l,\qquad r=m/A,\qquad j\ge0.
$$
$M\ge2$ 由 $A\ge A_R$ 及望远镜下界 $L_R(m)\ge2R$。又由 (6)，
$$
                  E\sum_i|d_i|=m L_R(m)\le M X_R r ,
$$
$e_i$ 同样。取充分大的固定 $C_3$，置 $B_0=C_3 M$。只要第一点 $\gamma_i\in B$，将两段中任一长度大于 $B_0r$ 的起点去掉，所舍次数的期望至多为 $2X_R/C_3$。

假定
$$
               l\le \rho r,\qquad B_0 r\le R/16 ,                  \tag{7}
$$
$\rho\in(0,1/8)$ 是稍后固定的小常数。此时三点都在 $B'$ 中，不涉及延伸的端点。第一段长度小于 $\rho r$ 的次数期望至多为
$$
       \frac1m\sum_{u\in B'}\sum_{|v-u|\le\rho r}E[N_uN_v]
                        \le C X_R X_{\lceil \rho r\rceil}/m
                        \le C'\rho X_R .
$$
这里第二点也限于 $B'$。首步用几何步长每个值概率至多 $1/m$，次步用 (4)，最后由 (1) 向上选二进半径。对第二段先把起点移到 $i+T$，放开原第一点的条件，也给同一上界。因此先取 $C_3$ 充分大，再取 $\rho$ 充分小，有
$$
 E\#\{ i:\gamma_i\in B,\quad
               \rho r\le |d_i|,|e_i|\le B_0r\}\ge c_* X_R/2.       \tag{8}
$$

## 剔除接近同向的三点

取 $0<\theta\le1/4$。在 (8) 中要求 $d_i,e_i$ 夹角不超过 $\theta$，则三点两两不同，且 (5) 给其次数期望上界
$$
                    C_\rho X_R B_0^3(\theta+1/r)^2 .              \tag{9}
$$
说明计数。按 $d\le|d_i|<2d$、$e\le|e_i|<2e$ 分二进档，$d,e$ 在 $[\rho r/2,B_0r]$。每个 $u=\gamma_i$，第二点至多 $C d^3$ 个，第三点至多 $C e^3(\theta+1/e)^2$ 个。后一式用长 $O(e)$、半径 $O(1+e\theta)$ 的圆柱盖住相应格胞。

(5) 中两个短距的二点分别至多为 $C A/d^2,C A/e^2$，因为[点值上界](../../infrared/scale.md)可用半径 $2d,2e$ 的盒单位，且这两个半径均落在 (1) 范围。两枚步长同时取指定值的概率至多为 $m^{-2}$。因此所求至多为
$$
     C_\rho X_R \frac{A^2}{m^2}(\theta+1/r)^2
              \sum_{d,e} d^3 e^3 (d^{-4}+e^{-4}).
$$
二进和至多为 $C_\rho B_0^3 r^2$，代入 $m=Ar$ 得 (9)。

取 $\theta=c_4 B_0^{-3/2}$，其中 $c_4>0$ 充分小。再要求 $r\ge c_4^{-1}B_0^{3/2}$，则 (9) 可由 $c_*X_R/4$ 上盖。剩下的每一项按余弦定理满足
$$
            D_i\ge \tfrac12\min\{|d_i|,|e_i|\}(1-\cos\theta)
                               \ge c r M^{-3}.
$$
所以 (6) 在每个这样的 $j$ 上给
$$
             L_R(m)-L_R(2m)\ge c \frac{X_R}{A} M^{-3}.             \tag{10}
$$

最后 $r$ 从 $X_l/A\le l$ 起逐次加倍。满足 (7) 及 $r\ge c_4^{-1}B_0^{3/2}$ 的档数至少是
$$
                    \log_2(R/l)-C-C'\log M .
$$
把 (10) 求和，左边至多为 $L_R(X_l)$，得到 $\log(R/l)\le C(1+\log M+M^4)$。由 $M\ge2$ 即得 (2)。整段推导没有先假定这些路径在任何连续参数下紧。
