# 只有一根最强空轴的真实开路也有二荷包络

研究推导，待复核。有限偶立方周期，三维最近邻，固定 $N\ge3$。作用为
$$
                     \sum_{ij}\sum_a J_a s_i^a s_j^a+h\sum_i Z_i ,
        \qquad J_X=\gamma\ge J_a\ge0,\quad h\ge0 ,
$$
空间齐次，$X,Y,Z$ 互异，任意 $Y$ 可以弱于 $X$。$\beta_*$ 取[局部弱腿](../fieldpower/outer.md)的各向同性参考点。记
$$
    K_{ij}=E X_iX_j,\quad S=\sum_j K_{ij},\qquad
       \max_a |J_a-\beta_*|+h+L^{-1}\le u .
$$
令 $X_R,m(R),\theta_R=m(R)/X_R,\Theta(u)$ 如[实际二荷包络](../stream/packet.md#允许两种键强和被动场的外腿估计)，其中 $3/2<\rho<3$。开路 $\Pi_{ab}$ 按一枚 $X$ 腿从 $a$ 走到另一枚 $X$ 腿 $b$，质量为 $K_{ab}$，允许非负窗。取两端都在全一窗 $\Sigma$，除以 $VS$ 得到 $\mathbf P$。$D$ 为步数。则存在 $c,\eta>0$，使 $u$ 充分小时
$$
             \boxed{\qquad
                 \mathbf E D\lesssim S\Theta(u).
                      \qquad}                                      \tag{1}
$$
这里 $\Theta$ 的可选尺度为 $1\le R\le c u^{-\eta}$。没有在整路上要求第二根等强轴。下文从[单强轴交换](asymmetry.md)转回这条真实路。

## 两根普通连接在同一点会合

用[物理余图时间](../turn/length.md#两个标记)，把每点的预算取 $1/2$，第 $i$ 点的总耗时为 $T_i$，$T_E=\sum_{i\in E}T_i$。令 $A_i(a,b)$ 为两枚 $i$ 腿分别到 $a,b$ 的指定连接，其中路色都用 $X$，标号互异且接法指定。则
$$
 \begin{aligned}
     A_i(a,b)&=\int T_i\,d\Pi_{ab},\\
     A_i(f,f)&\le K(i,f)^2\qquad(f\text{ 任意有号实表}),\\
     A_i(\Sigma,\Sigma)K(i,a)&\le2 S A_i(\Sigma,a)
                                                 \qquad(a\ge0).
 \end{aligned}                                                     \tag{2}
$$
第一式是一次时间切口，也可将两段在相同坐标处的最后与最初停留合并，积分给该次停留时间。第二式由[单强轴矩阵 (1)](../turn/slot.md)在无记录时取第一轴实场 $\epsilon e_i$，两起点按 $f$，除以 $\epsilon^2$ 后送零。两腿均通场，首项即两根指定连接。第三式将第二式用于 $f=\Sigma-Sa/K(i,a)$，并舍去 $A_i(a,a)\ge0$。这也给 $A_i(a,b)\lesssim K(i,a)K(i,b)$ 对非负窗成立，由二次型取带正系数的线性组合并优化。全程没有对两根路径实际加一根同强色。

## 局部的真实荷与时间

固定允许的 $R$，记 $z=X+\mathrm iY$，以 $C(P)$ 表相应的荷矩，$H_{ab}(x)=C(2x-a-b)$，在这里**真实荷不必平衡**。在边长 $O(R)$ 的任一格胞内，给定任意固定标签数上界 $d$ 和 $J>0$，可令各局部荷矩与参考值之差至多 $R^{-J}$ 乘任意小预定常数。确实沿用[每点相对熵和局部输运](../fieldpower/outer.md#弱腿一次矩的统一范围)，内盒上真实参数的改动每个体积只付 $C u$，周期图及参考态在空间都平移不变。故[近似交换](asymmetry.md)中的 $\delta$ 也可取这样的上界，因参考态上同号二点为零。下文只需要有限次预定的 $d,J$。只含一枚 $\Sigma$ 时用 $S$ 归一。

对局部的 $x,t$ 有
$$
         2 A_x(\Sigma,t)\le H_{\Sigma t}(x)
                    \le 8 A_x(\Sigma,t)+C\delta S .                \tag{3}
$$
确实沿任一 $X$ 段记 $v=(J_Y/\gamma)^{\text{步数}}$。真实荷标号在该段两端异号时乘 $1+v$，同号时乘 $1-v$。两枚 $+x$ 分别接到 $-\Sigma,-t$ 时有两种指定接法，各自因子在一与四之间。剩下只有 $x,x$ 相接及 $t,\Sigma$ 相接。只在这一部分把 $-t$ 翻到 $+t$，因子不减，故由 $C(2x+t-\Sigma)$ 上估，用[正的不平衡 (3)](asymmetry.md#同号小量只需在一侧出现)即得最后一项。

还有任意奇数 $n$ 次的实际时间切口。按位置 $x_1,\ldots,x_n$ 和给定时间顺序标记，原端点在 $t,\Sigma$，所得质量至多为
$$
       C\left(2\sum_{j=1}^n(-1)^{j-1} x_j-t-\Sigma\right).
$$
每次切开不改变真空权，所需接法各段都用异号，故各因子至少为一。这一步不需要估计高次同号泄漏。重合处同样把各次停留按连续切口拆分。

## 一枚外腿的时间矩

对直径和边长与 $R$ 可比的胞 $D_0$，有
$$
       \sum_{t\in D_0}\int T_{D_0}\,d\Pi_{\Sigma t}
                                      \le C S |D_0|m(R).           \tag{4}
$$
给出对[弱腿时间矩 (2)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#从外端交换时保留小比例)所需的修改。先固定奇数 $n\ge3$ 使 $n(3-\rho)>3$，取其中子胞 $E$ 边长 $s$，分离距离 $l\asymp s/L_0$，$L_0$ 充分大且固定。取 $x_1,\ldots,x_n\in E$，相互及离 $t\in D_0$ 至少 $l$，不限制自由腿 $\Sigma$。用上述时间切口的荷表 $P$，则
$$
     C(P)\lesssim B(l)^{n-1}
          \left[S B(l)+l^{-3}\sum_{j=1}^n
                                     \sum_{v\in E}A_{x_j}(\Sigma,v)\right].
                                                                    \tag{5}
$$
这里 $B(l)=m(l)/l^3$。参照原证明选取临界辅助距离、在正双荷中心各选一枚辅助点、作多个偶极的分母。局部比较只用无外腿矩，因而可以全部取参考值再付 $O(R^{-J})$。冻结两表共有的一枚正标签后，从 $-\Sigma$ 作[近似多标签交换 (1)](asymmetry.md#结论)。换出外腿的那一表与原证明相同。另一表中，普通外腿靠 $E[z_j\bar z_\Sigma]\le2S$，其余普通腿可与真空逐一交换，保留同样的平衡荷输出，只多可取任意负幂乘 $S$ 的误差。若终项为 $H_{\Sigma v}(x_j)$，由 (3) 改成 $C A_{x_j}(\Sigma,v)+C\delta S$。这样原证明在平均辅助点时仍保留 $l^{-3}$，不需逐个限定 $\Sigma$ 的位置。该证明对 $w$ 设的分离条件只用于抽出的局部表时须有其它标记相距 $l$，含 $w$ 的二点和 $H$ 一直保持原读数，故这里无需 $w$ 远离。若 $t$ 不在 $E$，仍然只用它距各标记至少 $l$ 和全在 $O(R)$ 盒内。

具体核对误差的量级。上述近似交换至多固定次数，每次在仅有一枚外腿时可以先归一，所有矩有一致常数界。由[局部弱腿的分母](../fieldpower/outer.md#弱腿一次矩的统一范围)，普通辅助点二点至少 $c R^{-2}$，至多 $n$ 枚偶极的分母至少 $c_n R^{-2n}$，每次局部替换及近似交换的误差可预先取到 $\epsilon R^{-10(n+1)^2}$。即使先对至多 $n$ 个辅助点求和，这些误差仍由 $S B(l)^n$ 支付，因 $B(l)\gtrsim R^{-\rho}$。$l$ 有界时用普通的外腿读数常数界。故 (5) 成立。

为便于核对，记 $Z_*$ 为一和所有递归子胞 $D'$ 上左端与 $S |D'|m(s')$ 的比值之最大，$s'$ 为子胞边长。对每一 $D'$，令 $U_j$ 为其中第 $j$ 层子胞 $E$ 的
$\sum_{t\in D'}\int T_E^n\,d\Pi_{\Sigma t}$ 之和。若在单个 $E$ 按时间独立选 $n$ 枚标记后分离概率不足一半，则某个半径 $s/L_0$ 的小球承载固定比例的时间，可由 $C_n U_{j+1}$ 支付，常数不依赖 $L_0$。这里只避开其它标记和 $t$。否则用 (5)，并以
$\sum_{x,v\in E}A_x(\Sigma,v)\le Z_* S |E|m(s)$ 支付和项。于是
$$
              U_j\le C_n U_{j+1}
                     + C_{n,L_0} Z_* S |D'|^2 s^{3(n-1)} B(s)^n .
$$
底层每点时间至多一，$U_j\lesssim_{n,L_0} S |D'|^2$。选 $L_0^{n(3-\rho)-3}>C_n$，再用 $B(s)\le(s'/s)^\rho B(s')$ 得
$U_0\lesssim Z_* S |D'|m(s')^n$。Hölder 回代给 $Z_*\lesssim Z_*^{1/n}$，即得 (4)。

## 回到任意长度的强轴

在 (2) 取 $i=0,\ a=\mathbf1_{Q_R}$，$K(0,a)\gtrsim X_R$ 由局部比较。把中心在 $Q_R$ 平均，近腿同时平移，得到
$$
      \sum_{v\in Q_R} A_0(\Sigma,v)
              \lesssim R^{-3}\sum_{x,v\in Q_{2R}} A_x(\Sigma,v)
              \lesssim S m(R).
$$
从而 $A_0(\Sigma,\Sigma)\lesssim S^2\theta_R$，故整路平均实际时间至多 $C S\theta_R$。选 $\eta$ 使 $S\gtrsim R^{10}$，按[局部行和的下界](double.md#两端的局部窗)仅需将局部输运半径扩大至固定高次。给定步数为 $d$，实际时间小于 $\epsilon d$ 的一切路径总质量，在固定起点、末端自由时至多
$$
           (6\gamma)^d(\epsilon d)^{d+1}/(d+1)! ,
$$
由单纯形体积、余图配分比至多一及 $N\ge2$。固定足够小的 $\epsilon$，二次以下步数矩的这一部分有常数上界。于是 $\mathbf E D\lesssim1+ S\theta_R\lesssim S\theta_R$。对所有允许的 $R$ 取最小值，证明 (1)。
