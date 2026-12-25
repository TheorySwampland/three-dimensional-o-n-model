# 可删去的反号辅助腿与普通二点不规则的区间

**研究推导，待复核。** 取[上批的模型、端点、选态和场单位](../scales/README.md)，$3\le N<\infty$。沿用[两组荷](../scales/groups.md)的 $g_r,b_r,X_r$，同窗两桥未归一律 $\Pi_2$、归一律 $Q$、独立律 $P$、分离盒 $I$、访问盒平均 $S_h$ 和较大窗的单色亏损 $D_R$。可在选定几何后一次扩大较大窗的平顶，使其覆盖下述全部格点和[绝对值估计 (10)](../ising/other.md)所需的双倍盒。

## 结论

记
$$
          p=\limsup\log_R(R^3 b_R),\qquad x=\limsup\log_R X_R .
$$
任取下列两条假设之一。
$$
          p>7/4,\qquad\text{或}\qquad 2p-x>21/13 .                 \tag{1}
$$
可以选出固定端窗 $f$、固定分离盒 $I$ 和无穷二进列，在该列上，所有相容的充分小二进 $h$ 且 $h^5R\ge1$ 都有
$$
             \boxed{\quad\int S_h^2\,d\Pi_2
                    \lesssim 1+h^{-45}\sqrt{D_R} .\quad}           \tag{2}
$$
先固定半径再取充分大的偶周期体积。不要求磁场 Wick 反设 W 或排除纯接触协方差子列。特别在 W 下，沿该列有只读两份访问集合的事件 $E_R$ 满足
$$
 P(E_R)\lesssim D_R^\xi,\quad Q(E_R)\gtrsim1,\quad
 I_Q(D_1;D_2)\ge c\log(1/D_R)-C .
$$
并有[同图增益 (6)、远项 (7)](../scales/interval.md)。确实 $D_R\to0$，按所引文取 $h$ 为 $(D_R+1/R)^{1/128}$ 向上取到二进数，新的误差仍有界。若只给该列的大窗亏损充分小，也有相同估计。本页没有证明 (1)。

## 需要的半径选择

写 $b=b_R,g=g_R$。以下先给出一套充分条件。存在 $1<\rho<3/2$ 使对 $1\le l\le R$ 有
$$
             b_l\lesssim b(R/l)^\rho,\qquad
             g_l\lesssim g(R/l)^\rho .                              \tag{3}
$$
固定 $3/2<\sigma<3$，$\mathcal B(s)=\max_{1\le l\le s}(l/s)^\sigma b_l$。取 $0<\omega<3/2$、$\mu>0$ 满足
$$
                          2\rho(1+\mu)<3 .
$$
给定充分小的固定 $\kappa>0$，对所用的各个二进距离 $r\le R$，能取二进 $s$ 使
$$
 \begin{gathered}
    c_\kappa r(r/R)^\mu\le s\le\kappa r,\qquad g_{s/256}\lesssim g_s,\\
    \frac{\mathcal B(s)^2}{g_s}
                   \lesssim \frac{b^2}{g}(R/r)^\omega .             \tag{4}
 \end{gathered}
$$
只在 $r(r/R)^\mu$ 充分大时要求 (4)。其倍增常数可独立于 $\kappa$，其余常数允许依赖固定参数。

由[真桥相遇](../meeting/critical.md)在 (3) 的无穷列中再取子列，固定端窗和分离盒。取
$$
                   2\rho/3<\delta<1/(1+\mu).
$$
对 $S_h^2$ 的两座 $h$ 小盒，先处理中心距小于 $4h^\delta$ 的项。沿用[盒平均和例外表](../scales/groups.md#盒平均和例外表)中的 $L_a(U)$ 和 $Z_U=h^{-3}L_1(U)L_2(U)$。在所有 $L_a(U)\le h^{3-\rho-\eta}$ 时，每盒与至多 $C h^{-3(1-\delta)}$ 座近盒配合，其 $Z$ 之和至多 $C h^{3\delta-2\rho-2\eta}$。先取 $\eta>0$ 使幂为正。由所引文 (5)、(6) 有 $\int S_h\,d\Pi_2\lesssim1$，坏集质量也可小于任一预定幂的常数倍，用同文 Cauchy 处理。仍按同文删去同盒中距离小于 $h^5R$ 的点对。

剩下 $i,k$ 同盒、$j,l$ 同盒，$r\le|i-j|_\infty<2r$，$r\gtrsim h^\delta R$，故 (4) 的 $s$ 满足 $hR=o(s)$，这里取 $h\downarrow0$。将证除至多 $C R^{12}h^{-6}\sqrt{D_R}$ 张位置表外，有
$$
             \int T_i^1T_j^1T_k^2T_l^2\,d\Pi_2
                     \lesssim \mathcal B(s)^4 (g/g_s)^2 .           \tag{5}
$$
$T$ 是格点真实停留时间。由[时间换为访问](../scales/ordinary.md#去掉时间并对位置求和)，指示乘积同样成立。第 $r$ 档表数至多 $C R^3r^3(hR)^6$，总归一因子为 $O(h^{-6}R^{-12}b^{-4})$。用 (4) 即给 $\sum_r(r/R)^{3-2\omega}\lesssim1$。例外项仍用[两组荷](../scales/groups.md)末段的混色反射上界 $C b^4 h^{-20\rho}$，总付 $C h^{-12-20\rho}\sqrt{D_R}$，故得 (2)。

## 只要求局部普通腿有下界

记 $A=g_s,B=\mathcal B(s)$。按[两组荷](../scales/groups.md#四个指定位置)记 $P_i,P_k$ 为 $z$，$P_j,P_l$ 为 $\bar z$，$Y=(e_1+\mathrm i e_3)\cdot s_f$。每枚 $P_a$ 另在 $a+s e_1$ 附近半径 $\epsilon s$ 的格盒中选一个点 $a'$ 放一根反号辅助腿 $P'_a$。同组两枚辅助腿的允许盒可相交。由 (4) 的倍增及[轴点邻域反射差](../../twoplane/average.md#从近端换到一座可平均的盒)，取固定 $\epsilon$ 很小，每组原腿与该组任一辅助腿的普通二点均与 $A$ 可比。组内不同原腿同号，组内辅助腿也同号，因而相应的自配为零。两组之间的普通二点均至多 $C\kappa A$，由轴向支配和[单点预测 (6)](../../../continuity/prediction.md#逐点的尺度比较)。

对同组的两个编号 $a,d$，要求
$$
            \langle P_aP_dP'_aP'_d\rangle\ge c A^2 .              \tag{6}
$$
若该组没有任何可用的辅助点对，则每个选择都有某项实色截断四点的模至少为 $c'A^2\gtrsim g^2$，因为两个跨号 Wick 配对都有正底。由[逐表绝对值和 (10)](../ising/other.md)及 $X_R\asymp R^3g$，这类四点组至多 $C R^{12}\sqrt{D_R}$ 个。对固定 $r$，每个失败的原点对至少贡献 $c s^6$ 个四点组，另一组原点对至多 $C R^6$ 种。故失败的原四点表数至多 $C R^{12}(R/s)^6\sqrt{D_R}$。按 $r\gtrsim h^\delta R$ 相加，由 $\delta(1+\mu)<1$ 得到 (5) 前的例外数。

成功时选好辅助点。对四个编号的任意子集 $J$ 都有
$$
                  \left\langle\prod_{a\in J}(P_a P'_a/A)\right\rangle
                              \asymp1 .                              \tag{7}
$$
上界由[普通配对估计 (4)](../../../large-charge/labelexchange.md#多标签交换)得出，所需有界项数只到八腿。若 $J$ 在同一组内，下界已经成立。否则各选一个不同组的编号，在其余偶极背景上用[四标签三角式 (1)](../../../large-charge/labelexchange.md#三角不等式)。如[多个辅助偶极的分母 (10)](../../../large-charge/tensorhardy.md#多个辅助偶极的分母)，两张各少一对的表有归纳正下界。交换两对的反号端所得两张表各有一组荷不平衡，普通配对都必须跨组，故归一后至多 $C\kappa$。依次按 $|J|=2,3,4$ 固定小 $\kappa$ 即证得 (7)。上述普通腿下界常数只用固定的倍增界，独立于 $\kappa$。所有低次的上下界可以先在无限态计算，固定 $R$ 后放宽常数传回充分大的有限图。

## 加倍原腿时删去辅助腿

用归一标签
$$
     U_a=P_a/\sqrt A,\quad V_a=P'_a/\sqrt A,\quad
     L_a=\sqrt A P_a/B,\qquad Y_*=\sqrt{A/g}\,Y .
$$
以下称 $U_a,V_a,Y_*$ 为普通腿。它们任意两枚的二点有界。实际使用中只选固定数目，$U_a,V_a$ 按编号各至多一次，$Y_*$ 可用四次。确实 $Y_*$ 自配为零，而 $\sum f\lesssim g^{-1/2}$，辅助点到端窗仍有固定空带，故与任一格点腿配对至多 $C$。任何这类普通腿的乘积矩也有界，由[单参数虚零点估计](../../symmetric/exponential.md#给每种访问次序自己的边权)用于所选腿之和，再保留指定项，颜色两两收缩非负。

对非空 $J$，考虑下列多项式
$$
    \left\langle
      \prod_{a\in J} U_a(V_a+t)(1+t L_a)
                  \prod_{F\in\mathcal L}(1+t F)\right\rangle ,
                                                                    \tag{8}
$$
$\mathcal L$ 为偶数枚其余普通腿，不能再用 $J$ 中的普通腿。它的常数项由 (7) 与一可比。系数非负，奇次为零。它在开右半平面无根。确实[可选次数的稳定性 (3)](../../nullcone/diagram.md#复颜色与两个可选次数)先为每条腿保留独立变量，随后把 $V_a$ 的变量换成 $1/t$ 并逐个乘 $t$ 即可。故二次系数有界即可推出最高次系数有界。这里最高次指每个括号都选含 $t$ 的项，这时恰删去所有 $V_a$。

先令 $J=\{a\}$。二次项不取 $L_a$ 时只有普通腿。若取 $L_a$ 且删除 $V_a$，所留矩为零。若取 $L_a$ 且另加普通腿 $F$，要估计 $\langle U_a V_a L_a F\rangle$。

* 若 $F$ 是格点腿，同号时矩为零。异号时两个普通端到 $a$ 的距离均至少 $s/2$。用[轴点链 (8)](../../../large-charge/tensorhardy.md#一个双荷与两个普通端)，原矩至多 $C BA$。具体在 $s/4$ 取中间轴点，所有用到的二荷轴距至少 $s/16$，故二荷花费至多 $C B$。除以 $AB$ 即足够。
* 若 $F=Y_*$，两根 $P_a$ 都要与其它腿接合，故把窗腿换成 $P'_a$ 的颜色只增不减。由[近远两端 (3)](../../twoplane/regular.md#结论)，原矩 $\langle P_a^2 P'_a Y\rangle$ 至多 $C B g\sum f\lesssim B\sqrt g$。所引文按 $\sigma$ 使用，(3) 比它所需的纪录更强，且 $\mathcal B(|a-a'|_\infty)\lesssim B$。乘归一权 $1/(B\sqrt g)$ 即得所需界。此步保留远腿的整个 $g$。

因此一处加倍的 $U_a L_a$ 与其余任意偶数枚允许的普通腿的乘积期望有界。若普通腿中还要保留 $V_a$，则在 (8) 将该处的 $V_a+t$ 换成固定 $V_a$，$\mathcal L$ 改取其余奇数枚普通腿。常数项不变，二次项包含在刚估计的表内，最高次仍有界。

取 $J$ 为两处。二次系数中只有同时选两枚 $L$ 还待处理，因只选一枚的情形已经允许保留或删去它的辅助腿。两处同组时同时加倍使总荷不平衡，矩为零。两处异组时，两枚双荷和两枚辅助腿的四个位置全都互距至少 $s/2$。由[分离多点 (1)](../../twoplane/envelope.md#分离多点)，每枚双荷至多付 $CB$，两根辅助腿各付 $C\sqrt A$。总归一权恰为 $1/(A B^2)$。两处版最高次因而有界。如上，可将两根辅助腿中的任意子集改成固定腿，按奇偶调节其它普通腿，使最高次为偶数。

最后取四个编号全体为 $J$，$\mathcal L$ 中只取四份 $Y_*$。二次项至多加倍两处，已全部控制。读最高次得
$$
        \left\langle P_i^2P_k^2P_j^2P_l^2 Y^4\right\rangle
                       \lesssim B^4(g/A)^2 .
$$
用[两组荷 (4) 后的切口](../scales/groups.md#再固定四枚腿)，即得 (5)。这个方法没有用 $G(i-j)$ 的下界。

## 从上增长指数选择纪录

先说明 (3) 所含的普通增长。若只知 $b_l\lesssim b(R/l)^\rho$，对任意固定 $1<\rho<3$ 都有 $g_l\lesssim g(R/l)^\rho$。指数大于 $3/2$ 时这是[普通增长 (1)](../../twoplane/regular.md#结论)。指数较小时沿用[同指数的说明 (4)](../../discovery/tilt/leg.md#普通点的高阶预测和差分)。该说明所用的两个证明仅依赖任意有限分量的零场估计，辅助偶极允许任意正指数，分格只需选择固定奇数 $m$ 使 $m(3-\rho)>3$。无需采用该页后文振幅分块和时钟输入。

给定 (3) 和任意 $\mu>0$，取不大于 $\kappa r$ 的最大二进 $t$，沿 $t,t/256,\ldots$ 取首个 $s$ 使 $g_{s/256}\le C_*g_s$。选 $C_*$ 足够大，独立于 $\kappa$。若在 $s=t/256^j$ 以前全失败，则
$$
 C_*^j g_t\le g_s\lesssim (R/t)^\rho 256^{\rho j} g,
 \qquad g_t\gtrsim(R/t)g .
$$
最后一式用单点预测。故可使 $256^j\lesssim(R/t)^\mu$，只需 $\mu\log_{256}(C_*/256^\rho)>\rho-1$。在 $t(t/R)^\mu$ 充分大时必在 $s\ge256$ 处成功，因为若到此还全失败，再下一步的半径仍应至少为 $c t(t/R)^\mu$。另取 $C_*\ge256^{2\sigma}$，便有
$$
              \frac{\mathcal B(s)^2}{g_s}\le
                          \frac{\mathcal B(t)^2}{g_t}.              \tag{9}
$$

若 $p>7/4$，取 $\max(1,3-p)<\rho<5/4$，取 $R^\rho b_R$ 的二进向上纪录。由轴向不增，任意整数向下取二次幂只差固定系数，故有无穷纪录，且 (3) 成立。任取 $\sigma\in(3/2,3)$ 和足够小的 $\mu>0$，由 $\mathcal B(t)\lesssim b(R/t)^\rho$ 和 (9) 即得 (4)，$\omega=2\rho-1$。

### 合并两种轴值的纪录

若 $2p-x>21/13$，选
$$
           \max(1,3-2p+x)<\tau<18/13 .
$$
取 $\lambda$ 从下充分接近 $6-\tau$，置 $\sigma=(\lambda+\tau)/2$，故 $3/2<\sigma<3$ 且 $\sigma<\lambda$。取 $\rho>\tau$ 充分接近 $\tau$，使
$$
             \mu=\frac{\rho-1}{\lambda},\qquad
                 \omega=\rho(1+\mu)<3/2 .
$$
可行性来自 $\tau(1+(\tau-1)/(6-\tau))=5\tau/(6-\tau)<3/2$。

只在二进 $t$ 定义
$$
     A_t^*=\max_{u\le t,\ u\ {\rm dyadic}}(u/t)^\lambda g_u,\qquad
               F_t=t^\tau b_t^2/A_t^* .
$$
因 $u^3 g_u\lesssim X_u\le X_t$ 且 $\lambda>3$，有 $A_t^*\lesssim X_t/t^3$。沿取得 $p$ 的二进列 $F_t\gtrsim t^{\tau+2p-x-3-o(1)}$，故有无穷多个向上纪录 $R$。对每个这样的 $R$，
$$
      b_l^2\le b^2(R/l)^\tau A_l^*/A_R^*
                    \le b^2(R/l)^{\tau+\lambda}
            \qquad(l\le R,\ l\ {\rm dyadic}).                        \tag{10}
$$
先把二荷界从二进 $l$ 推到全部整数，得到指数 $\sigma$。若已得指数 $\gamma\in[\rho,\sigma]$，则同指数的普通增长给 $A_l^*\lesssim (R/l)^\gamma g$，因 $\gamma<\lambda$。由 $A_R^*\ge g$，(10) 的首个不等式将二荷指数改进到 $(\gamma+\tau)/2$。有限步便得 (3)。

对任意二进 $t\le R$，在 (10) 首式中用 $A_l^*\le(t/l)^\lambda A_t^*$ 于 $l\le t$。由 $2\sigma=\lambda+\tau$ 及一般整数向下取二次幂，
$$
       \frac{\mathcal B(t)^2}{g_t}
           \lesssim \frac{b^2}{g}(R/t)^\tau\,\frac{A_t^*}{g_t} .
                                                                    \tag{11}
$$
仍取 $t$ 为不超过 $\kappa r$ 的最大二进数。取达到 $A_t^*$ 的 $u$。

* 若 $u\ge t(t/R)^\mu$，直接取 $s=u$。由于 $A_u^*=g_u$，倍增常数至多 $256^\lambda$。在 (11) 用 $u$ 代 $t$，右侧不超过 $C(b^2/g)(R/t)^{\tau(1+\mu)}$。
* 若 $u<t(t/R)^\mu$，由 (3) 和单点预测，
  $$
       A_t^*/g_t\lesssim
          (u/t)^{\lambda-\rho}(R/t)^{\rho-1}
          \le (R/t)^{\rho\mu}.
  $$
  从 $t$ 按 (9) 选择 $s$，结合 (11) 得上界 $C(b^2/g)(R/t)^{\tau+\rho\mu}$。

这两种情形都给 (4)，故完成 (2)。整个选择只在最后用到较大窗亏损的数值，未对中间各个环带假定统一的离轴下界。阈值 $21/13$ 来自上面两段费用的平衡，未作最优性主张。
