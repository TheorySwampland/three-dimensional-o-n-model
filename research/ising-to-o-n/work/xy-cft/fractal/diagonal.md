# 任意两外端的同号局部双腿压到真二荷

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。用全格自由态的
$$
  g_s=\langle z_0\bar z_{s e_1}\rangle,\qquad
  b_s=\sqrt{\langle z_0^2\bar z_{s e_1}^2\rangle},\qquad
  \Gamma_s=s^3 b_s,\qquad z_j=e^{\mathrm i\theta_j}.
$$
以下有限原格子图中 $C(P)$ 为整数荷表 $P$ 的复磁矩，$G(i,j)=C(i-j)$，$H_{xy}(i)=C(2i-x-y)$。允许任意减弱边强至 $0\le J_e\le\beta_\chi$。先把振幅吸收进边，读数用单位角。取 $Q=Q_s$，$n=|Q|$，$s$ 充分大。

## 结论

有固定 $L,C_*<\infty$。若 $Q_{Ls}$ 内原格完整，$x,y$ 在该盒外，允许两端重合，则
$$
 \boxed{\qquad
   \frac1{n^2}\sum_{i,j\in Q} C(x+y-i-j)
             \le C_*\,\frac{g_s}{b_s}\ \frac1n\sum_{i\in Q} H_{xy}(i).
       \qquad}                                                       \tag{1}
$$
更一般地，$x,y$ 可各自为非负端权，按两份标签分别线性延拓。即使 $G(x,y)$ 或 $G(x,Q),G(y,Q)$ 极小，右边仍只用当前图上的真实响应。证明不要求柱曲率界 H。

若另有 [H](../../os/vector/twist.md)，可取 $\mathscr L(s)=\exp(C\sqrt{\log(2+s)})$。设 $\mu_{xy}$ 是[单份普通桥](../../switch/visit/ordinary.md)，总质量 $G(x,y)$，$T_i$ 是实际时间。对可能已经任意削弱的外部，
$$
 \boxed{\qquad
  \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
       \le \frac{\mathscr L(s)}{\Gamma_s}
                          \int\sum_{i\in Q_{10s}} T_i\,d\mu_{xy}.
       \qquad}                                                       \tag{2}
$$
此式中把完整空间及端距常数 $L$ 放大十倍。于是把[Ising 的无场窗接触估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean)中的接收体积换成了 XY 单份普通桥的二荷时间。这里不允许在外部指定任意有号场。

## 第一枚外腿的普通响应

只须做点端。写
$$
       A_j=G(y,j),\qquad \bar A=\operatorname{Av}_{j\in Q_{2s}} A_j,
            \qquad M_{ij}=C(x+y-i-j).
$$
若 $\bar A=0$，由普通 Wick 比较即有 (1)。以下设 $\bar A>0$。对 $Q_{2s}$ 内任意两点，$G(i,j)\gtrsim g_s$；相距 $\gtrsim s$ 时也有 $G(i,j)\lesssim g_s$。还有
$$
                          A_i\gtrsim\bar A\qquad(i\in Q_{2s}).        \tag{3}
$$
这是[完整邻域到任意弱端](../arm/transfer.md#真实外端)及[单点比较 (2)](../amplitude/point.md#三维窗)，用零场及固定的大 $L$。在同一盒中有 $\sum_{j\in Q_{2s}}G(i,j)\lesssim n g_s$，由补到全格及[普通正规变化](../normalization.md)。

取充分大的固定 $K$ 和充分小的 $\delta>0$，使
$$
     F_i=\{j\in Q:\ |j-i|_\infty\ge\delta s,\ A_j\le K\bar A\}
$$
对每个 $i\in Q$ 均有 $|F_i|\ge 3n/4$。用[一次差向交换 (3)](../../large-charge/dipole.md#输入和交换)，在两份源 $x+y-i-u,y-v$ 之间从 $x$ 出发，得
$$
                   M_{iu} A_v\le M_{iv} A_u+M_{uv} A_i .
$$
对 $v\in F_i\cap F_u$ 平均，左边用 (3)，右边可扩大和式。对 $i,u$ 再平均可得
$$
         \frac1{n^2}\sum_{i,u\in Q}M_{iu}
                  \lesssim\frac1{n^2}\sum_{i\in Q}\sum_{j\in F_i}M_{ij}.
                                                                    \tag{4}
$$
这里以真实 $A_u$ 计价再求和，没有假定每点 $A_u\lesssim\bar A$。只须在 $F_i$ 中合并两腿。

## 一枚普通近腿和任意弱外腿

固定 $i\in Q$。对所有 $j\in F_i$，
$$
                         H_{yj}(i)\gtrsim b_s A_i .                 \tag{5}
$$
具体写出[指定根换位](../arm/fixed.md#在环带里移到指定根)在不对外腿作任何比较时的用法。在 $i+Q_{\lfloor\delta s/8\rfloor}$ 取 $u,v$，可找出 $\gtrsim n^2$ 对距 $i$ 及彼此均 $\gtrsim s$ 的点对，满足
$$
                         H_{uv}(i)\gtrsim g_s b_s .
$$
确实由[未动标记的留盒证明](../amplitude/late.md#一枚未动的标记)，对这些分离点对的和有 $c n^2 g_s b_s$ 下界。该证明先用全格分离三点，将标记与两近腿在三个互离小盒求和，以上占据二阶矩和出大盒界删掉离开完整空间的贡献，选一枚标记再平移到 $i$。因此可以保留固定比例分离。逐项上界 $C g_s b_s$ 由补满格及[一枚远腿 (2)](../../large-charge/onefar.md#结论)给出。再加 $A_u,A_v\le K'\bar A$ 仍有同阶点对数，取 $K'$ 充分大即可。

由[同号三角 (3)](../../large-charge/collisionlimit.md#两条格点比较)，
$$
         H_{uv}(i) A_i\le H_{yu}(i) G(i,v)+H_{yv}(i)G(i,u).
$$
故有 $\gtrsim n$ 枚近腿 $v$ 满足 $H_{yv}(i)\gtrsim b_s A_i$。固定其中一枚为 $v$，其余只取与它相距 $\gtrsim s$ 的，构成 $E$，仍有 $|E|\gtrsim n$。这些腿到 $j$ 距离均 $\gtrsim s$。令
$$
               P=2i-y-v,\qquad D_{ab}=C(P-a+b)/C(P).
$$
对 $a,b\in E\cup\{j\}$，在 $P-a+b$ 与 $i-v$ 之间从 $i$ 作差向交换：
$$
   G(i,v) C(P-a+b)
    \le C(i-v-a+b) C(P)+C(i-v-y+b) H_{va}(i).
$$
第一项中的四点按普通 Wick 至多 $C g_s[G(a,b)+g_s]$。第二项中的四点至多 $C g_s(A_i+A_b)\lesssim g_s A_i$，这里才用 $A_b\lesssim\bar A$ 及 (3)。又 $H_{va}(i)\lesssim g_s b_s$。除去分母得
$$
         D_{ab}\lesssim G(a,b)+g_s,\qquad
                       D_{jw}\asymp g_s\quad(w\in E),
$$
最后的下界用[双份乘积](../../infrared/charged.md#证明) $D_{jw}D_{wj}\ge G(j,w)^2$。

对[背景开迹的一访与二访 (1)](../../switch/background.md#定理)取背景 $-P$，从 $j$ 至 $v$，对 $E$ 的访问数作 Cauchy，
$$
   \left(\sum_{w\in E}D_{jw}D_{wv}\right)^2
       \le 4D_{jv}\sum_{w,t\in E} D_{jw}D_{wt}D_{tv}
       \lesssim D_{jv} n g_s^2\sum_{t\in E}D_{tv}.
$$
最后只用局部二点行和。于是 $D_{jv}\gtrsim n^{-1}\sum_{w\in E}D_{wv}$。乘回 $C(P)$ 即为 (5)。

## 在另一背景上合并同号腿

仍固定 $i$，换背景为 $y-i$，记
$$
     K_{uv}=C(y-i+u-v)/A_i,\qquad
                m=\min_{j\in F_i} K_{ji}.
$$
由 (5)，$m\gtrsim b_s$。还有
$$
       m\le K_{ji}\lesssim m,\quad
             K_{jk}\lesssim G(j,k)+g_s\qquad(j,k\in F_i).           \tag{6}
$$
首式取实现最小值的 $v\in F_i$，用
$$
         H_{yj}(i)G(i,v)\le H_{yv}(i)G(i,j)+H_{jv}(i) A_i
$$
及 $H_{jv}(i)\lesssim g_s b_s$。次式由普通 Wick 的 $G(j,k)+G(i,j)A_k/A_i$ 及 (3) 得出。这里无需对 $m/b_s$ 作上界。

注意 $K_{xj}=M_{ij}/A_i$，$K_{xi}=H_{xy}(i)/A_i$。再次应用背景一访与二访，这次从 $x$ 到 $i$，得
$$
   m^2\left(\sum_{j\in F_i}K_{xj}\right)^2
       \le 4 K_{xi}\sum_{j,k\in F_i} K_{xj}K_{jk}K_{ki}
       \lesssim K_{xi} n g_s m\sum_{j\in F_i} K_{xj}.
$$
末步用 (6)。若末和为零则无需估计，否则约去它，乘回 $A_i$，得到
$$
           \frac1n\sum_{j\in F_i} M_{ij}
                        \lesssim (g_s/b_s)H_{xy}(i).
$$
由 (4) 即得 (1)。两次背景开迹仅在估计磁矩时使用，未将它的访问指标等同于普通桥的访问指标。

## 命中与时间

假设 W、H。记 $C_{Q_s}$ 为将 $Q_s$ 上所有角钉到零后所得磁矩。由[实际触及比较](../winding/replace.md#实际触及)、[任意两枚同号外腿的硬端替换 (1)](../smoothing/exchange.md#小盒替换)，
$$
      \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
              \le C_{Q_s}(x+y)
              \le \frac{\mathscr L(s)}{g_s}
                       \operatorname{Av}_{i,j\in Q_{10s}}M_{ij}.
$$
按 (1) 及固定倍率可比，右侧至多
$C\mathscr L(s)\Gamma_s^{-1}\sum_{i\in Q_{10s}}H_{xy}(i)$。单份复单位普通桥有[实际时间恒等式](../pressure/mass.md#在原测度保留一条配对) $\int T_i\,d\mu_{xy}=H_{xy}(i)/2$，即得 (2)。若给图外端及边乘振幅，先将边端的振幅吸收进耦合，两侧再同乘 $x,y$ 的读数振幅。时间只在完整区域中计。若另有[固定剂量正场检验](../winding/replace.md#结论)，同证可取 $\mathscr L(s)=C$。
