# 确定整数荷的局部保幺通道

**条件定理，研究推导待复核。** [平面方形](channel.md)中所有标签的荷还可取成同一个指定整数。具体地，令 $I_q(W,s)$ 为支在空间边长 $W$、时间区间 $(-s,s)$ 的原磁代数内，满足
$$
             \sum_j V_j^*V_j=1,\qquad
             \beta_\theta(V_j)=e^{\mathrm i q\theta}V_j
$$
的可数操作表的真空平均能量下确界，$q\in\mathbb Z$。在该页的三项假设下，
$$
 \boxed{\begin{aligned}
        &I_q(W,s)<\infty,\qquad
               I_q(W,s)\ge a_*|q|^{3/2}/(W+2s),\\
        &\limsup_{|q|\to\infty} W I_q(W,s)/|q|^{3/2}\le a_* .
       \end{aligned}}                                               \tag{1}
$$
可令 $s/W$ 充分慢地趋零而得到等价。输出正规态完全在荷 $q$ 上，对类空补保持真空。仍允许多个标签。第一行的有限性只用磁共形子列及 $1/2<\Delta<1$。

## 类空处分离的有界测试

取中心双锥半径 $r$，即 $|t|+|y|<r$，$A=A^*$ 在其中的实磁代数。$B=B^*$ 有界，要求 $A$ 在平面实时间移动 $|t|<R$ 时仍与 $B$ 交换，$R>4r$。记 $A^\circ=A-\omega(A)$，$\sigma_A=\|A^\circ\Omega\|$。有
$$
          |\omega(A^\circ B^\circ)|
                \le C(r/R)^\Delta \sigma_A\sigma_B .                \tag{2}
$$
在 $u>r$ 时，[四分之一转动 (1)](../radial/quarter.md#结论)放缩到 $u$，用[真空外谱隙](../../../ising-to-o-n/work/xy-cft/screen/trace.md#每对二值报告给出定量互信息)得
$$
                     \|e^{-uH}A^\circ\Omega\|
                         \le (r/u)^\Delta \sigma_A .
$$
自伴有界读数适用由[实闭包 (2)](../../../ising-to-o-n/work/xy-cft/modular/local.md#结论)即得。对更小 $u>0$ 右侧更大，仍有此界。函数
$(A^\circ\Omega,e^{\mathrm i zH}B^\circ\Omega)$ 在上半平面全纯，实区间 $(-R,R)$ 上由交换为实。反射到下半平面，对半径 $R/2$ 的圆周取平均。因 $\Delta<1$，$|\sin\theta|^{-\Delta}$ 可积，给出 (2)。$B$ 允许读已做过的任意多个操作的联合事件，右边只用其真空标准差。

## 不留失败标签的单位荷

在固定单位小盒取一份[局部荷一操作 (3)](../insertion/tail.md#局域单位荷算子)，记成功算子 $U$、失败算子 $V$。二者分别有荷一和零，$U^*U+V^*V=1$，成功率 $p=\omega(U^*U)>0$，一阶时间导数有界。用精确伸缩律，在半径 $r_j$ 的小双锥内作副本 $U_j,V_j$，其导数范数至多 $C/r_j$。这些小双锥在单位盒内沿空间直线依次放置，中心相邻距离为 $c j^{-2}$，$r_j=c' j^{-A}$，$A>2$，$c'$ 足够小。常数选择使第 $j$ 份在移动 $c''j^{-2}$ 内仍与前面全部类空。

置 $P_0=1$，$P_j=\prod_{i\le j}V_i^*V_i$，$w_j=\omega(P_j)$。由 (2) 和 $0\le P_j\le1$，
$$
 \begin{aligned}
    w_j&\le(1-p)w_{j-1}+C j^{-\Delta(A-2)}\sqrt{w_{j-1}}\\
       &\le (1-p/2) w_{j-1}+C' j^{-2\Delta(A-2)}.
 \end{aligned}
$$
迭代得 $w_j\le C(1+j)^{-a}$，$a=2\Delta(A-2)$。$P_j$ 递降，真空在单位盒内分离，故强趋零。于是
$$
                   F_j=U_j\prod_{i<j} V_i
$$
全有荷一且 $\sum_j F_j^*F_j=1$。

由于 $2\Delta>1$，可固定 $A$ 使 $a>A+1$，再选 $\theta>0$ 使 $a(1-\theta)>A+1$。先截到第 $N$ 步，加上末尾全失败操作。对这一保幺列 $\mathcal F_N$，把能量导数移到每一步，得
$$
     \sum_{F\in\mathcal F_N} F^*[H,F]
        = \sum_{j\le N} P_{j-1}\big(U_j^*[H,U_j]+V_j^*[H,V_j]\big).
                                                                    \tag{3}
$$
每一步括号内自伴，范数至多 $C/r_j$，与前面各因子交换。因而对于与该盒严格类空的任意正收缩 $D_0$，
$$
 \left|\omega\!\left(D_0\sum_{F\in\mathcal F_N} F^*[H,F]\right)\right|
    \le C\sum_{j\le N} j^A\min\{\omega(D_0),w_{j-1}\}
    \le C'\omega(D_0)^\theta .                                      \tag{4}
$$
这里严格类空包括一个短时间移动余量，故也同导数交换。取 $D_0=1$，舍掉末项的非负能量，再送 $N\to\infty$，得到单位荷的所求有限平均能量。负单位荷取内部反射。放在空间、时间同放缩的半径 $r$ 小盒时，(4) 多乘 $1/r$。任意固定个单位荷用互离小盒即可，平均能量按[分离通道](../lattice/kraus.md)相加。

## 小余量内纠正总数

设 $W=1$，只考虑 $q>0$。给定 $\eta>0$，按[方形上界](channel.md#精确的平均荷)和[同一空间内的有限光滑列逼近](../match/instrument.md#磨光时间和截断标签)，固定一份有限列 $\mathcal C$，有确定标签荷，平均荷 $\nu>0$，真空能量 $E$ 满足
$$
               E\le(a_*+\eta)\nu^{3/2}.
$$
它可在空间单位格胞内严格留隙，时间半宽小于该余隙，且一阶时间导数有界。这里用到了方形上界可同时收窄时间和向内收缩空间。设各标签荷绝对值至多 $B$。

在空间单位正方形内留一枚边长 $1-\eta$ 的主正方形，另在其外取一枚正边长、留有固定间隙的正方形备用。取
$$
                N=\lfloor\sqrt{q/\nu}\rfloor,\qquad n=N^2 .
$$
主正方形排 $N\times N$ 个 $\mathcal C$，倍率为 $(1-\eta)/N$。用 $\sigma$ 记联合标签，$C_\sigma$ 记其算子，$b(\sigma)$ 为荷数之和，概率取 $\|C_\sigma\Omega\|^2$。由保幺性和分离，标号在一、二个格胞上的边缘由这些格胞单独读出。把单胞的荷读数写成该胞中的自伴算子 $\sum_j b_j C_j^*C_j$，模至多 $B$。由 (2)，相隔 $k$ 个格步的协方差至多 $C_B(1+k)^{-\Delta}$，近邻直接用有界性。因此
$$
      \mathbb E b(\sigma)=n\nu,\qquad
      n^{-2}\operatorname{Var}b(\sigma)\to0,\qquad
      \mathbb E |q-b(\sigma)|=o(n).                                 \tag{5}
$$

备用正方形排 $C_B'n$ 枚互离小盒，半径可取 $c_{\eta,B}/N$，足够容纳正负两个方向的所有纠正操作。对每个 $\pm$ 和 $1\le j\le (2B+2)n$，若
$$
                      \pm(q-b(\sigma))\ge j
$$
就使用对应的单位荷列，否则使用恒等。上界 $|q-b(\sigma)|\le(2B+2)n$ 对充分大 $q$ 成立。各次使用不同小盒。这样所有联合标签的荷都严格为 $q$，以主标签分组求和即见保幺。所有盒的时间半宽是 $O_{\eta,B}(N^{-1})$，符合任意固定的 $s>0$。

为核算能量，先把每个单位荷列截在同一有限长度并保留失败项。按主标签分组，因类空交换，对主格胞的导数项在所有纠正结果上求和后完全保留。对某次纠正的导数项，其余纠正列求和消去，恰是 (4) 的左式去掉绝对值，$D_0$ 为触发这次纠正的主标签的 $C_\sigma^* C_\sigma$ 之和。若触发概率为 $p_{\pm,j}$，所有纠正多付的能量至多
$$
            C_{\eta,B} N \sum_{\pm,j}p_{\pm,j}^{\theta}
               \le C'_{\eta,B} N n^{1-\theta}
                         (\mathbb E |q-b(\sigma)|)^\theta
               = o(n^{3/2}).
$$
利用单个末态能量非负，舍弃未成功的末项后令截断长度趋于无穷，保留上述上界。无需假设每次成功与主标签统计独立。

主格胞能量恰为 $n^{3/2}E/(1-\eta)$。由于 $q/n\to\nu$，总能量除以 $q^{3/2}$ 的上极限至多 $(a_*+\eta)/(1-\eta)$。最后令 $\eta\downarrow0$，得到 (1) 第二行。下界直接来自[任意保幺列的下界](channel.md#结论)。
