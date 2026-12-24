# 只余一根空轴时的两次标记

**研究推导，待复核。** 取任意有限各向同性球面铁磁图，$N\ge3$，允许两组非负场 $H_i X_i+h_i Y_i$，$X,Y,Z$ 是三根互相垂直的单位轴。$\langle\cdot\rangle$ 指此图上的均值。任取两张非负表 $f,g$，用 $X_f=\sum_i f_i X_i$ 等记号。写
$$
   U_{ij}=\langle Z_i Z_j\rangle,\qquad K=f^{\mathsf T}U g,\qquad
   m=\max(\langle Y_f\rangle,\langle Y_g\rangle),\qquad
   x=\max(\langle X_f\rangle,\langle X_g\rangle).
$$
在实配对展开中取四枚带号的标记腿，分别两枚在 $f$、两枚在 $g$。指定每对的第一枚各接到一枚 $Y$ 场腿，两枚第二腿互连。所得权除以配分记为 $P$，标记路都按一色收缩。则
$$
       \boxed{\qquad
          0\le P\le C\big[m^2 K+
                  \min\{K^2,m^2(x+m)^2\}\big].
              \qquad}                                               \tag{1}
$$
常数绝对。若 $x=0$，利用 $\min(K^2,m^4)\le m^2 K$，这给出[转动时间轴](../disorder/tilt-current.md)的同种上界。允许 $x>0$ 而 $N=3$ 时，这里保留了一项误差。下文另记两种辅助估计，其中同一个终端到场可以用任意多枚标签。

## 没有内部连接和只有一条内部连接

称一批测试腿全都接到真实场的项为全接场项。每腿指定场的颜色时，未指定的配对及真空部分都照常收缩。所有这种指定质量都非负，见[实场配对路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。

取 $0\le b\le1$，将指定接 $X$ 场的每条腿乘 $b$，接 $Y$ 场乘一。把每条腿的位置表都取为 $f+g$，再对场的颜色求和。$k$ 枚有号腿的全接场项之和至多为 $[2(m+b x)]^k$。事实上令
$$
           z=Y+b X+\mathrm i\sqrt{1+b^2}\,Z .
$$
$z$ 对应的复向量与自身的双线性内积是零，故上述质量恰为 $\langle z_{f+g}^k\rangle$。在实轴 $(Y+b X)/\sqrt{1+b^2}$ 和 $Z$ 组成的平面中，实轴的背景非负，正交补内可有任意实场。按[两荷源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)及[同号导数](harmonic.md#改变场强的两个界)，有
$\langle z_{f+g}^k\rangle\le\langle z_{f+g}\rangle^k$，即得所称上界。把任一腿的位置表缩到 $f$ 或 $g$ 仍保持。

再取 $A=X$ 或 $Y$，令 $m_{A,f}=\langle A_f\rangle$。给定 $l+1$ 枚在 $f$ 的标签，指定其中一枚接到 $g$ 处另一枚标签，其余 $l$ 枚都接 $A$ 场，记归一后的质量为 $D_l^A$。则
$$
      \boxed{\qquad D_l^A\le K\,m_{A,f}^l .\qquad}                   \tag{2}
$$
一种直接证明是用 $z=A+\mathrm i Z$，写
$$
      L(r)=\langle e^{r z_f}\rangle,\qquad
      Q_\pm(r)=\frac{\langle z_g^\pm e^{r z_f}\rangle}{L(r)},\qquad
            z^+=z,\quad z^-=\bar z .
$$
差的系数恰为
$$
       L(r)(Q_-(r)-Q_+(r))=2\sum_{j\ge0}D_j^A\,\frac{r^{j+1}}{j!}.
$$
确实全接场项相消，余项中只有 $g$ 到 $f$ 的一条连接，双线性内积给二，并可在 $j+1$ 个位置选一枚与 $g$ 相连。

对 $Q_--Q_+$ 使用[二元行列式表示](../center/product.md#二元行列式)。在同一份稳定逼近上只改第二标记的符号，以 $\sigma=\pm1$ 区分 $z^\pm$，有
$$
     Q_\sigma(r)=Q_\sigma(0)
                  -\sigma r\,\operatorname{tr}
                      [(I+rR_\sigma)^{-1}T_\sigma T_\sigma^{\mathsf T}],
       \qquad
     L(r)=\det(I+rR_\sigma),\quad R_\sigma\succeq0 .
$$
这里每次代入 $z_g^\pm$ 后的 $Q_\sigma$ 指逼近多项式对该第二变量在零处的对数导数。式子由所引表示直接对右下块微分得到。对 $R_\sigma$ 作正交对角化后，
$L(r)\operatorname{tr}[(I+rR_\sigma)^{-1}T_\sigma T_\sigma^{\mathsf T}]$
是分别删去一个一次因子的乘积的非负线性组合。它逐系数不超过 $L(r)\operatorname{tr}(T_\sigma T_\sigma^{\mathsf T})$。两种符号的 $Q_\sigma(0)$ 在极限相等，两迹之和趋于 $2K$，故逐阶取极限给出
$$
                    D_l^A\le K\langle z_f^l\rangle\le K m_{A,f}^l .
$$
这一步也适用于标记表有共同支撑和标记腿同点的情况。

## 让两个虚部带相反的背景分量

取 $0<b\le1$，令
$$
   B=Y_f+\mathrm i(\sqrt{1-b^2}Z_f+bX_f)
           +Y_g+\mathrm i(\sqrt{1-b^2}Z_g-bX_g),\qquad
            F(t)=\langle e^{tB}\rangle=\sum_j c_j t^j .
$$
两个组内都没有自身收缩，跨组收缩为 $2b^2$。写 $d=m+b x$。全接场上界及 (2) 给
$$
 \begin{aligned}
   |c_1|&\le C d,\qquad
   |c_2|\le C(d^2+b^2 K),\qquad
   |c_3|\le C(d^3+b^2 K d),\\
   \operatorname{Re} c_4&\ge
                   2 b^2 P-C(d^4+b^4 K x^2).                       \tag{3}
 \end{aligned}
$$
说明最后两处计数。三阶若恰有一条跨组连接，余下的那条通场路与该连接的一端同组，用 (2) 的 $l=1$。四阶中全接场项的模至多 $C d^4$，两条跨组连接给非负实数。只有一条跨组连接时，若余下两腿一端各一，则两枚都接 $Y$ 给 $2b^2P$，因为每组各可选哪一腿被连接，恰消掉 $2!2!$。都接 $X$ 时另乘 $(\mathrm i b)(-\mathrm i b)=b^2$，也是非负实数。若余下两腿同组，都接 $X$ 时才会有负实部，按 (2) 的 $l=2$ 至多损失 $C b^4 K x^2$。两种颜色各一的贡献都纯虚。

以 $Y$ 为时间方向，对 $\operatorname{Re} t>0$，逐点附加场的时间实部为 $(f_i+g_i)\operatorname{Re}t$，其余坐标的虚部模至多为该数。由[锥管定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，$F$ 有在此半平面无零点的多项式逼近。可先给 $Y$ 补严格正的共同实场，最后再送零；所有逼近按常数项归一。它们的系数可以是复数。取
$$
                    G(t)=F(t)\overline{F(\bar t)} .
$$
于是 $G$ 的逼近都是常数项一的实多项式，其根在闭左半平面。由[实因子比较](../disorder/tilt-current.md#只有左半平面根时的系数)，
$$
             [t^4]G\le [t^4]\exp\{([t]G)t+([t^2]G)t^2\}
                        \le C(d^2+b^2 K)^2 .
$$
在第一步将负实根或共轭根对分别用 $1+a t$ 或 $1+a t+c t^2$ 的因子表示，$a,c\ge0$，再逐因子用指数上界，最后取逼近的极限。另一方面
$$
          [t^4]G=2\operatorname{Re} c_4
                        +2\operatorname{Re}(c_1\bar c_3)+|c_2|^2.
$$
代入 (3)，就有 $b^2 P\le C(m^2+b^2 x^2+b^2 K)^2$。取
$b^2=m^2/(m^2+x^2+K)$，得 $P\le C m^2(m^2+x^2+K)$。若 $m=0$，直接令 $b$ 趋零。

还有一个上界。全部指定质量非负，故
$$
              P\le \langle Y_f Z_f Y_g Z_g\rangle
                          \le m^2 K+K^2 .
$$
末步用[两点二次谐波 (1)](../center/product.md#同一强平面中的两点二次谐波)在 $Y,Z$ 平面上作比较。该证明的两个方向各改成非负表 $f,g$ 后，稳定性及四阶行列式完全一样。取这两个上界的较小者即得 (1)。
