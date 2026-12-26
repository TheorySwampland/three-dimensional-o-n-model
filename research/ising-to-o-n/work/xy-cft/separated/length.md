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
                          \big(1+\log(R/l)\big)^{1/2}.
        \quad}                                                       \tag{2}
$$
常数只依赖 $c_0,D$ 及模型。若 $A_l\gtrsim A$，则这给出 $E\sum_i|\gamma_{i+T}-\gamma_i|\gtrsim l X_R (1+\log(R/l))^{1/2}$，其中 $T$ 取均值 $X_l$。若 $A_R\gtrsim A$，(2) 的右侧至少有 $R(1+\log(R/l))^{1/2}$ 的量级。

因此下面是[严格超一次相对增长](first.md#一项有向比较)的一个充分条件，尚未在真实模型证明。取 $c_0$ 使[右方极小值](first.md#同一盒上的两次试验)全部合格。对每个固定 $K\ge2$，只在这些极小值 $R$ 及 $A_l\ge A/K$ 的二进 $l\le R$ 上，若取均值 $X_l$ 的几何步长时有
$$
       \boxed{\qquad
          E\sum_{i\in\mathbb Z}|\gamma_{i+T}-\gamma_i|
                           \le C l X_R\, \omega(R/l),
            \qquad \omega(t)=o\big((\log t)^{1/2}\big),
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

对 (4) 次式需保留[真空删环给出的双访](../../ising-i/trace.md#双访)。单翻中间段会多出 $G(u,v)^2$，在短距上过大。具体地，记 $E_*$ 为接触 $u,v$ 的边，$n_e$ 为两份合计重数。则
$$
        N_uN_v\le C\exp\left(\sum_{e\in E_*}n_e\right)
                     \mathbf1_{\{u,v\in\gamma\}} .
$$
这对 $u=v$ 也成立。指数权等于把 $E_*$ 上耦合乘 $\mathrm e$，两份都改。记改后配分与二点为 $Z_*,G_*$。由[单边有源指数矩](../../large-charge/twotrail.md#单点次数与访问概率)，逐边变更，每步的真空配分及任一两点有源配分之比均在 $[1,C]$ 内。至多十二条边，故 $Z_*/Z\le C$、$G_*(a,b)\le C G_D(a,b)$ 对任意端点成立。在改后图上用双访，再换回原图，得到
$$
 E[N_uN_v]\le
   C\,\frac{G_D(u,v)
      (G_D(x,u)G_D(y,v)+G_D(x,v)G_D(y,u))}{G_D(x,y)} .
$$
此式即给 (4) 次式。

对 (5)，用[指定切口的翻转](../../large-charge/differenceend.md#有限图上的翻转计数)，只翻和方向，差方向固定。同时翻转 $u$ 到 $v$ 的段和 $w$ 到 $y$ 的尾段。$y$ 处原负端直接改正，$u,v,w$ 处各添两枚有编号外腿。新两份物理源为
$$
                 x-u+v-w,\qquad y-u+v-w .
$$
按编号找回两段，再恢复三个切口，故任一原有序三次访问均已计入。每份矩由复 Wick 至多为 $C a_R(G(u,v)+G(v,w))$。每个切口使配对阶乘分母多一因子，按新源律平均这三个半度的乘积由[固定荷数的重数界](../../switch/visit/mark.md#余荷固定时的边占用矩)一致控制。除以 $G_D(x,y)$，得到 (5)。此处可与[切开多枚标记](../../switch/visit/mark.md)比较。

## 按实际步数作凸比较

设 $\phi:[0,\infty)\to[0,\infty)$ 递增凸，$\phi(v)\le v$。定义
$$
          H_\phi(m)=E\sum_{i\in\mathbb Z}
                     \frac{T}{m}\phi\left(\frac{A|\gamma_{i+T}-\gamma_i|}{T}\right).
$$
固定 $m\ge1$，令 $T,U$ 为均值 $m$ 的两枚独立几何步长，与路径独立。写
$$
   d_i=\gamma_{i+T}-\gamma_i,\quad
   e_i=\gamma_{i+T+U}-\gamma_{i+T},\quad
   \xi_i=A d_i/T,\quad \zeta_i=A e_i/U,\quad
   \lambda=T/(T+U).
$$
令
$$
  \Delta_i=\lambda\phi(|\xi_i|)+(1-\lambda)\phi(|\zeta_i|)
                        -\phi(|\lambda \xi_i+(1-\lambda)\zeta_i|)\ge0 .
$$
则
$$
       H_\phi(m)-H_\phi(2m)
                \ge \frac18 E\sum_i\frac{T+U}{m}\Delta_i .         \tag{6}
$$
确实取均值二的正几何数 $K'$，相加 $K'$ 枚独立的均值 $m$ 几何步长，得到均值 $2m$ 的几何步长，由概率母函数直接验证。把 $K'$ 支连续位移的总速率写为按各自步数加权的向量平均，再用凸性。每段前的时间平移在全整数求和中不改变总和。按 $2m$ 除并取平均，所有子段之和给 $H_\phi(m)$。只保留 $K'=2$ 时的亏损，其概率为 $1/4$，便得 (6)。
记
$$
         M=\frac{A L_R(X_l)}{X_R}\ge2,\qquad
         m=2^j X_l,\qquad r=m/A,\qquad j\ge0.
$$
$M\ge2$ 由 $A\ge A_R$ 及望远镜下界 $L_R(m)\ge2R$。在 (6) 先取 $\phi(v)=v$，便有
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
这里第二点也限于 $B'$。首步用几何步长每个值概率至多 $1/m$，次步用 (4)，最后由 (1) 向上选二进半径。对第二段先把起点移到 $i+T$，放开原第一点的条件，也给同一上界。

只保留 $m\le T,U\le 2m$，其概率有绝对正下界，且该事件与路径独立。因此先取 $C_3$ 充分大，再取 $\rho$ 充分小，有
$$
 E\#\{ i:\gamma_i\in B,\quad m\le T,U\le2m,\quad
               \rho r\le |d_i|,|e_i|\le B_0r\}\ge c_5 X_R.        \tag{8}
$$

## 两段速度与方向

现在取
$$
                           \phi(v)=v-\log(1+v).
$$
在 (8) 中，$\lambda\in[1/3,2/3]$，两个速率 $a=|\xi_i|,b=|\zeta_i|$ 至少为 $\rho/2$。若两速率比不在 $[1/2,2]$，则
$$
       \Delta_i\ge \log(1+\lambda a+(1-\lambda)b)
             -\lambda\log(1+a)-(1-\lambda)\log(1+b)\ge c_\rho .
$$
事实上 $(1+a)/(1+b)$ 或其倒数一致大于一，最后一差只依赖这个比和 $\lambda$，在所述范围有正下界。

否则 $|d_i|/|e_i|\in[1/4,4]$。按 $d\le |d_i|<2d$ 分二进档，$d\in[\rho r/2,B_0r]$，置 $h=d/r$，两速率都与 $h$ 可比。对夹角 $\theta_i$，有
$$
                     \Delta_i\ge c_\rho h(1-\cos\theta_i).
$$
这是在凸性之后保留 $\phi$ 在 $v=\lambda a+(1-\lambda)b$ 和 $w=|\lambda\xi_i+(1-\lambda)\zeta_i|$ 间的增量。因 $v\ge\rho/2$，在 $[(v+w)/2,v]$ 上 $\phi'$ 有正下界，又由余弦定理 $v-w\ge c h(1-\cos\theta_i)$。

在一个这样的档内，只取 $\theta_i\le\theta\le 1/4$，则三点互异。由 (5)，这些项的次数期望至多
$$
                     C X_R h^2(\theta+1/d)^2 .                     \tag{9}
$$
对每个 $u=\gamma_i$，第二点至多 $C d^3$ 个，第三点至多 $C d^3(\theta+1/d)^2$ 个，用长 $O(d)$、半径 $O(1+d\theta)$ 的圆柱盖住相应格胞即可。(5) 中两个短距的二点都至多为 $C A/d^2$，因为实际距离至少 $l$ 且均与 $d$ 可比，可在 (1) 范围内用[盒单位上界](../../infrared/scale.md)。两步长同时取指定值的概率至多为 $m^{-2}$。故次数期望至多为
$$
          C R^3 a_R \frac{A^2 d^2}{m^2}(\theta+1/d)^2 ,
$$
即 (9)。

给定充分小的常数 $\delta>0$。若 $\Delta_i<\delta/M$，则必在可比的分支且 $\theta_i\le C_\rho\sqrt{\delta/(Mh)}\le1/4$。代入 (9) 并对 $h$ 求二进和，总次数期望至多
$$
   C_\rho X_R\sum_h(\delta h/M+r^{-2})
          \le C'_\rho X_R\big(\delta+r^{-2}\log(2M)\big).
$$
再要求 $r\ge C_6\sqrt{\log(2M)}$，取 $C_6$ 充分大，上界可压到 $c_5 X_R/2$。所以 (6) 给
$$
                 H_\phi(m)-H_\phi(2m)\ge c X_R/M                  \tag{10}
$$
在每一个满足这些要求的 $j$ 上成立。

最后 $r$ 从 $X_l/A\le l$ 起逐次加倍。满足 (7) 及 $r\ge C_6\sqrt{\log(2M)}$ 的档数至少是
$$
                    \log_2(R/l)-C-C'\log M .
$$
把 (10) 求和，左边至多为 $H_\phi(X_l)\le A L_R(X_l)=M X_R$，得到 $\log(R/l)\le C(1+\log M+M^2)$。由 $M\ge2$ 即得 (2)。整段推导没有先假定这些路径在任何连续参数下紧。
