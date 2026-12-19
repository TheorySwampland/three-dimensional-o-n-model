# 在固定临界温度同时定位荷谱和固定端激发

这里把[亚临界峰值](peak.md)的谱损失移到 $\beta_\chi$ 本身。难点是过去的刚度纪录不能约束未来全部尺度的化学势压强。改用平板在三个相邻长度的曲率差，结合真实自由侧壁的[周长误差](rim.md)。用到仓库[临界零剩余刚度](../continuity/onset.md)这一尚待复核的研究稿输入。

## 定理

取三维最近邻铁磁 XY，零场，$\beta=\beta_\chi$。记
$$
 M=(8R+1)^2,\quad s_n=\lim_{r\to\infty}\frac{t_n(B_r)}{|B_r|},
 \quad a_n=n s_n,\quad x_n=n a_n.
$$
$t_n(B_r)$ 为长 $n$ 的固定端曲率，横向始终自由。用原传递 $K_R$，将荷 $q$ 扇区的正交归一特征函数和相对真空的能量记为 $\phi_{q,i},e_{q,i}$，从 $e_{q,0}=E_q(R)$ 起。硬端谱权为
$$
 B_q(m)=\sum_i w_{q,i}e^{-m e_{q,i}},\qquad
 w_{q,i}=\frac{|\phi_{q,i}(\mathbf0)|^2}{|\phi_{0,0}(\mathbf0)|^2},
 \qquad \Pr_{q,m}(i)=w_{q,i} e^{-m e_{q,i}}/B_q(m).
$$
如[传递谱证明](../lee/spectrum.md)，谱函数取连续版本，两端层内边计半权。

若 $\sup_R\mathcal T_R=\infty$，存在二进纪录 $n\to\infty$ 与自由方截面 $B_R$，记
$$
 X=x_n\to\infty,\qquad L=R/n,\qquad Y=M a_n/R\asymp L X.
$$
这些量满足
$$
 1\le L\le C\log(2+X)[\log\log(10+X)]^2,\qquad
 t_n(B_R)\asymp LY .
$$
在这一列**同温度、同截面**的传递谱上，有
$$
 \boxed{\quad
 c\min\{q^2/Y,L|q|\}\le R E_q(R)
       \le C\min\{|q|+q^2/Y,\ Y+q^2/Y\},\qquad q\in\mathbb Z .
 \quad}                                                               \tag{1}
$$
因而 $Y\le |q|\le LY$ 时 $R E_q\asymp q^2/Y$，且若 $L\to\infty$，则
$$
 |q|/Y\to\infty,\quad |q|/(LY)\to0
 \quad\Longrightarrow\quad E_q(R)\sim q^2/(2M a_n).                    \tag{2}
$$
对某些固定 $\eta,c_0,c,C>0$，同时对 $|q|\le \eta Y$ 和整数 $c_0 n\le m\le 2c_0 n$，
$$
 \boxed{\quad
 \Pr_{q,m}\{cY/R\le e_{q,i}-E_q(R)\le C L^2Y/R\}
       \ge 1-C e^{-cX}.
 \quad}                                                               \tag{3}
$$
特别是 $q=0$ 的中性角反射偶谱也必须满足此式。相比亚临界选峰，代价是可能出现的对数级长宽比和相应的谱带展宽。常数只依赖模型，$L$ 在本文表示长宽比较所用的半径与时间之比，固定端的读取时间另记 $m$。截面是题设的 $B_R$，没有把读取时间改写成 $2R+2$。

## 选择有下降的尺度

由[平板与标准柱双向比较](force.md)及 $s_n$ 递减，假设推出二进 $x_n$ 无界。由[平板恒等式 (1)](slab.md)和上述临界输入，
$$
 a_{2n}\le a_n,\qquad a_n\longrightarrow0 .
$$
写 $\delta_j=1-a_{2n}/a_n$，$n=2^j$。有 $0\le\delta_j<1$ 及 $x_{2n}=2(1-\delta_j)x_n$。固定 $\delta_*=1/16$。

若有无穷多个严格纪录满足 $\delta_j\ge\delta_*$，选这些纪录，称为情形一，置 $d=\delta_*$。否则从足够大的纪录起，每个二进长度都是纪录，因下一步至少乘 $2(1-\delta_*)>1$。称为情形二。可取无穷多个这样的 $j$ 令 $d=\delta_j$，同时有
$$
 0<d\le\delta_*,\quad d\ge\frac{c}{j\log^2 j},\quad
 \delta_{j-1}\le\tfrac32d,\qquad \sup_{i\ge j}\delta_i\le 2d .          \tag{4}
$$
若 $\limsup\delta_j>0$，取趋近上极限的子列即可。若 $\delta_j\to0$，则由 $a_n\to0$ 有 $\sum_j\delta_j=\infty$。从无穷多个 $\delta_i\ge1/(i\log^2 i)$ 出发，先移到 $i$ 以后的尾最大值（允许 $i$ 本身）。若前一步大于当前值的 $3/2$，就向前退一步，直至不再满足该严格不等式。每退一步仍是从该点起的尾最大值。因初始值的下界及 $\delta<1$，至多退 $O(\log i)$ 步，故所得 $j\ge i-O(\log i)$，满足 (4)。情形二有 $j\asymp\log X$，由每步的上下增长率得到。

两种情形均取 $R=\lceil D n/d\rceil$，$D$ 是足够大的固定常数。则 $L\asymp 1/d$ 且有定理的对数上界。以下省略 $B_R$，取 $D$ 使[周长误差 (2)](rim.md)给出
$$
 (1-d/100)M s_n\le t_n\le M s_n=LY.                                   \tag{5}
$$
注意 $X\asymp Y/L$，故 $d^2 t_n\asymp X$。对任一固定二进比例 $r=2^{-b}n$，$b\ge0$，纪录性给 $t_r\le M s_r\le4^b M s_n$。

## 零场荷谱

下界直接用[两长度夹逼 (1)](bracket.md)的 $l=n$。为得上界，在同一截面找一个二进 $r\asymp R$，使
$$
 t_r\asymp Y,\qquad t_{r/2}\le C Y .
$$
情形一取 $r=n$ 即可，因 $L$ 是有界常数。情形二取不超过 $R/D$ 的最大二进整数 $r$，则 $n\le r\le R$。由 (4)，
$$
 1\ge a_r/a_n\ge(1-2d)^{\log_2(r/n)}
                  \ge \exp[-C d\log(2/d)] .
$$
该下界一致为正，$d\to0$ 时趋一。用 $r$ 也是纪录及周长误差得所需 $t_r$ 下界，$t_{r/2}$ 的上界由 $s_{r/2}\le4s_r$ 得到。按[两长度夹逼 (1)](bracket.md)取上界的长度为 $r,r/2$，
$$
 R E_q\le C(Y+q^2/Y).
$$
在 $|q|\le Y$ 时对 $\lceil Y\rceil$ 用此界，利用 $E_q/q$ 在正整数上不减和反射得到 $R E_q\le C|q|$，证得 (1)。若 $L\to\infty$，必在情形二且 $d\to0$，上述 $a_r/a_n$ 的估计对所有 $n$ 到 $R$ 间的二进长度均成立（将对数中的常数相应扩大），故[两长度夹逼 (4)](bracket.md)给出 (2)。

## 两种下降都迫使中性谱权减小

在选定的截面上用总量
$$
 F_m(A)=\log\frac{Z_m(-\mathrm i A)}{Z_m(0)},\qquad D_m=\log\sum_q B_q(m).
$$
由[角乘积、二倍比较与谱矩](slab.md)在取横向极限前的论证，
$$
 \tfrac12 A^2 t_m\le F_m(A)\le(\cosh A-1)t_m,\qquad
 0\le D_m\le2\log(2)t_m .
$$
$D_m$ 递减。下面证明存在统一固定的二进比例 $\tau>0$，使
$$
 D_{\tau n}-D_n\ge c X .                                                \tag{6}
$$

**情形一。** 取 $\tau=1/256$，$k=\tau n$。由[逐荷比较](proof.md)及[平板公式 (6)](slab.md)，
$$
 \begin{aligned}
 F_n(A)&\le D_k-D_n+(n-k)M g_\beta(A/(n-k))\\
 &\le D_k-D_n+\frac{1-\tau}{2}M s_{2n}
          [\cosh(2A/(1-\tau))-1].
 \end{aligned}
$$
用到固定截面倾斜增压不超过 $M g_\beta$。括号所在项的二次主项为 $\tfrac12 A^2 M s_n(1-\delta_j)/(1-\tau)$。因 $\delta_j\ge1/16$，由 (5) 并取固定充分小正 $A$，得到 $D_k-D_n\ge c M s_n\ge cX$。这里没有对更远的未来刚度使用纪录上界。

**情形二。** 在同一截面，$D_m+F_m(m A/n)$ 关于 $m$ 凸，因它是正权指数和的对数，指数斜率为 $q A/n-e_{q,i}$。因此
$$
 \tfrac32 F_n(A)-F_{n/2}(A/2)-\tfrac12 F_{2n}(2A)
 \le D_{n/2}-\tfrac32 D_n+\tfrac12 D_{2n}\le D_{n/2}-D_n .
$$
用 $|A|\le1/2$ 及上面的二次夹逼，左边至少为
$$
 \tfrac12 A^2\left(\tfrac32 t_n-\tfrac14 t_{n/2}-2t_{2n}\right)
       -C A^4 M s_n .
$$
这里 $s_{n/2}\le4s_n$。由 (5) 和另外两个长度的平板上界，括号除以 $M s_n$ 后至少为
$$
 d-\frac{\delta_{j-1}}{2(1-\delta_{j-1})}-\frac{3d}{200}\ge c d .
$$
末步用 (4) 和 $d\le1/16$。取 $A^2=c_1d$，$c_1$ 充分小，得 $D_{n/2}-D_n\ge c d^2M s_n\ge c'X$。由递减性仍可用 $\tau=1/256$，这证明了 (6)。

由[端角平均](force.md)，$0\le D_m-\log B_0(m)\le C+\tfrac12\log(1+t_m)$。因为 $t_{\tau n}\le C LY\le C' L^2 X$，对数上界为 $o(X)$。于是有
$$
 \log B_0(\tau n)-\log B_0(n)\ge c_2 X.                                \tag{7}
$$
此式只涉及同一有限截面的荷零、角反射偶特征函数，因为奇函数在全零端的值为零。

## 传给一整段荷

由[接线串接](bracket.md)及 Fourier 系数比较，有
$$
 e^{-m E_q} B_0(m)\le B_q(m)\le B_0(m).
$$
置 $c_0=\tau/2$。对 $c_0 n\le m\le\tau n$，若 $|q|\le\eta Y$，由 (1) 取 $\eta$ 足够小，得 $nE_q\le C\eta Y/L\le c_2 X/2$。故
$$
 \mathbb E_{q,m}e^{-(n-m)(e_{q,i}-E_q)}
 =e^{(n-m)E_q}\frac{B_q(n)}{B_q(m)}
 \le \exp(n E_q-c_2 X)\le e^{-c_2 X/2}.
$$
因 $nY/R=Y/L\asymp X$，得到 (3) 的低能尾。另一方面取 $b=n/1024$，则 $m-b\ge n/1024$，
$$
 \mathbb E_{q,m}e^{(m-b)(e_{q,i}-E_q)}
 \le \frac{B_q(b)}{B_q(m)}
 \le \exp(D_b+mE_q)\le \exp(C LY).
$$
用 $n L^2 Y/R=LY$ 得 (3) 高能尾，证明完毕。

在整段证明中，横向热力学极限只用于选择尺度及作一侧比较，谱权均在原自由截面取，未改变温度。临界性用于情形二的下降选择。有序相可以有 $\sum_j\delta_j<\infty$，不能沿用这一步。

若要排除这种临界纪录，现已足以只在上述候选列的某个读取时间给出中性偶谱权
$$
 \Pr_{0,m}\{e_{0,i}\le o(Y/R)\}\ge\exp[-o(X)] .
$$
此处的 $o$ 指沿候选列取极限。尚无此种下界。另一方面 (1) 的线性窗增长到 $Y$，(2) 的二次区间却从比 $Y$ 大的荷开始，固定正整数 $q$ 再令 $R\to\infty$ 时不能使用 (2) 推出所需超线性增长。
