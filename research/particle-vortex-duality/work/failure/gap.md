# 隔开越来越远的两份真空磁窗

**研究推导，待复核。** 继续用[方涡阵列](fold.md)的连续单侧 GG、$M_R$、单位立方 $D$、真实压强 $g$。以下 $v$ 可为任意固定支在 $D$ 内部的实光滑向量窗，取 $sF_\delta$ 时用该页的 $a_\delta$。全部空间长度除以 $R$ 读。只用真空，不要求规范侧已经有小恒源三次界。

## 留空的二分阵列

取 $0<\lambda<1$，按轮数 $k\ge1$ 置
$$
    b_k=2\left\lfloor\frac{\lambda 2^k}{(k+1)^2}\right\rfloor,\qquad
    L_0=1,\qquad L_k=2L_{k-1}+b_k,\qquad
    d_\lambda=\left(1+\sum_{i\ge1}2^{-i}b_i\right)^{-3}.
$$
$d_\lambda\uparrow1$ 于 $\lambda\downarrow0$。令 $W_0=v$。在第 $k$ 轮依次沿三轴镜射，每一小步在当前盒与镜像盒之间留宽 $b_k$ 的空带，镜面在空带中央。在原盒保留原表，镜像上用负几何反射，空带为零。记小步 $j=3k-3+i$ 后的表为 $W_j$，此时共 $2^j$ 枚实胞。第 $k$ 轮末外盒为 $[0,L_k]^3$。

将一小步前的阵列移到当前方向的正时间侧，最近盒壁在时间零。记这份表为 $U_{j-1}$，$K_R$ 为此方向真空反射空间在观察坐标中的能量，等于物理 Hamiltonian 的 $R$ 倍。定义
$$
 \begin{aligned}
     A_j &=M_R(W_j),\qquad
     \psi_{R,j}=[\exp\{Z_R(U_{j-1})-A_{j-1}\}-1],\\
     D_{R,j}(v)
        &= A_j-2A_{j-1}
         =\log\left(1+
                  \|e^{-b_k K_R/2}\psi_{R,j}\|^2\right)\ \ge0 .
 \end{aligned}                                                     \tag{1}
$$
等式是反射内积，减掉的一正好是常数向量的正交投影。故只须读两份互为镜像的**紧支真空实窗**及其中一份的对数矩。也允许 $b_k=0$，因为支撑离本胞壁有正距。

定义
$$
   S_R(v)=M_R(v)+\sum_{j\ge1}2^{-j}D_{R,j}(v)
                       =\lim_{j\to\infty}2^{-j}A_j .
$$
有精确夹逼
$$
   \boxed{\qquad
       C_R(d_\lambda v;D)
               \le d_\lambda S_R(v)\le d_\lambda C_R(v;D).
           \qquad}                                                  \tag{2}
$$
上式对每个 $R,v,\lambda$ 分别成立。与[方涡式 (3)](fold.md#一枚光滑无散方涡)合并即
$$
   \boxed{\qquad
        R^3g(a_\delta d_\lambda s/R)
            \le d_\lambda
               \left(M_R(sF_\delta)+
                   \sum_{j\ge1}2^{-j}D_{R,j}(sF_\delta)\right).
             \qquad}                                                \tag{3}
$$
这里可在每个 $k$ 把 $b_k$ 换成任意非负偶数，只要 $\sum 2^{-k}b_k<\infty$。选上面的值是为了让空带只比阵列直径小对数平方。

## 恢复整张阵列

$b_k$ 偶数，故镜面落在半整数或整数的二倍坐标为偶数的地方，也即在整数坐标上。各实胞在整格上的位置和取向与原来无空带的完整反射阵列相合。于是[真空棋盘 (2)](fold.md#任意长方体胞)逐实胞给 $2^{-j}A_j\le C_R(v;D)$，并证明正项和有限。

以下先固定 $R,v,\lambda$。令 $V$ 为无空带的整张无限反射表，按每轴二周期。第 $k$ 轮末的表是 $V$ 在一批整胞上的限制，该批位置为三个一维集合的直积。一维长度为 $L_k$，保留数为 $2^k$。设 $d=d_\lambda^{1/3}$，$e_k=2^{-k}L_k-d^{-1}\to0$。一维集合在 $[0,L_k]$ 内的计数分布除以 $L_k$、坐标除以 $L_k$ 后弱趋于 $d$ 倍 Lebesgue 测度。事实上对任一固定 $m$，最外 $m$ 次平分的总空隙比例为 $o_k(1)$，留下的 $2^m$ 段长度相同、实胞数也相同。取 $k\to\infty$ 后送 $m\to\infty$ 即得。按胞号奇偶分开仍各得一半，因为每对最内层胞有一奇一偶，在上述每个完整段内两色同数。各份一维分布函数一致收敛，因极限无点质量。

可以取偶数 $r_k\to\infty$、$r_k/L_k\to0$，使长度为 $r_k$ 的每段内分别有 $(d+o(1))r_k/2$ 个奇、偶实胞，只在段完全落入 $[0,L_k]$ 时要求。只须令 $r_k/L_k$ 比分布函数的最大误差趋零慢。在每轴用 $[0,r_k)$ 内的所有偶数平移，将 $W_{3k}$ 取算术平均。每次平移保持 $V$，所以除去相对体积趋零的边带，平均表是 $(d_\lambda+o(1))V$，误差在整胞系数上一致。其余带上系数有界。与 $d_\lambda V\mathbf1_{[0,L_k]^3}$ 的二次范数差为 $o(L_k^{3/2})$。故由凸性、平移不变性及固定 $R$ 的 Maxwell 连续性，
$$
    L_k^{-3}M_R(d_\lambda V\mathbf1_{[0,L_k]^3})
           \le L_k^{-3} M_R(W_{3k})+o(1)
                      \longrightarrow d_\lambda S_R(v)
$$
其中箭头读右端。没有用对 $R$ 一致的 Maxwell 常数。

左端趋于 $C_R(d_\lambda v;D)$。上界已经由棋盘给出。为证下界，注意一方向的无空带偶数 $2n$ 张复制，在其它方向已固定的条件下，其指数矩恰为
$\langle\Omega,(T^*T)^n\Omega\rangle$ 或 $\langle\Omega,(T T^*)^n\Omega\rangle$，$T$ 是[棋盘证明](fold.md#任意长方体胞)中的单板算子。故每张板的对数矩按偶数不减，逐方向用此事实即可。$L_k$ 对 $k\ge1$ 均为偶数。得到 (2)。

## 对红外匹配的后果

假设所有固定紧支光滑磁窗的实对数矩收敛到[临界 XY](fold.md#先长阵列与先送尺度)的 $M_X$，使用该处 $c_*$ 和尺度不变性。每一小步的 $D_{R,j}$ 收敛到 $D_{X,j}$，定义相同。置
$$
    B(v,\lambda)
          =\lim_{m\to\infty}\limsup_{R\to\infty}
                  \sum_{j>m}2^{-j}D_{R,j}(v) \quad\in[0,\infty].
$$
由于所有项非负，若 $S_X(v)=M_X(v)+\sum 2^{-j}D_{X,j}(v)$ 有限，则
$\limsup_R S_R(v)=S_X(v)+B(v,\lambda)$。对 $v=sF_\delta$，$s$ 充分大，$S_X(v)$ 有限且
$$
          \limsup_{s\to\infty}s^{-3} S_X(s F_\delta)\le c_* .
                                                                    \tag{4}
$$
直接在所有外盒 $[0,L_k]^3$ 上用[最大单位增压 (7)](../insertion/vector.md#最大单位增压)已经给有限性。为保住精确系数，可在 XY 中用同页的棋盘 (6)，只对实胞求和。每胞在剂量 $p^3s$ 的全部无空带复制再用该页 (7)，每胞至多 $(c_*+o_s(1))p^9s^3$，因为 $X$ 的尺度不变性、$|F_\delta|\le1$ 及复制表一致光滑。取 $p\downarrow1$ 得 (4)。

写 $c^*=\limsup_{h\downarrow0}g(h)/h^3$。对全部这样的固定 $s$，
$$
     a_\delta^3 d_\lambda^2 c^*
          \le s^{-3}\big(S_X(s F_\delta)+B(s F_\delta,\lambda)\big).
                                                                    \tag{5}
$$
所以一枚方涡、一个固定充分大实剂量下 $B<\infty$ 已足够得 $g=O(h^3)$。若 $\delta,\lambda$ 各可任意小，且分别有一列 $s\to\infty$ 满足 $B(s F_\delta,\lambda)=o(s^3)$，便有 $c^*\le c_*$。

特别地，若上界失败，固定足够小的 $\delta,\lambda$ 及任意充分大的固定 $s$，都可在 $R\to\infty,\ j\to\infty$ 的某一列上看到
$$
           D_{R,j}(sF_\delta)\ \ge\
                          c s^3\,2^j/(j+1)^2 .                    \tag{6}
$$
因为 (5) 使 $B$ 有正的 $s^3$ 量级下界，而 $(j+1)^{-2}$ 可和。实际上在这条不等式中可以要求 $c$ 沿子列无界。此时两窗间距至少为各自直径的 $c_\lambda/(j+1)^2$，而直径按 $R\,2^{j/3}$ 增长。换言之，必须在如此宽的无源带上保留接近体积阶的对数增量。这里检测的两份窗各自是方涡的有限阵列，并非只对单个方涡作二点测量。

## 谱上的充分条件

只需对每个所需固定 $v,\lambda$，有 $\theta<1$、$C<\infty$ 和充分大的 $R,j$，使
$$
   \log\left(1+\|\mathbf1_{\{K_R\le E\}}\psi_{R,j}\|^2\right)
          \le C\,D^\theta(E+D^2),\qquad
                   E\ge D^2,\qquad D=2^{j/3}.                      \tag{7}
$$
则 $B(v,\lambda)=0$。事实上以谱分解先在 $E=D^2$ 截一段，其余用
$$
    1+\|e^{-b_k K_R/2}\psi_{R,j}\|^2
         =\int_0^\infty b_k e^{-b_k E}
                   (1+\|\mathbf1_{\{K_R\le E\}}\psi_{R,j}\|^2)\,dE .
$$
因 $b_k\gg D^\theta$，得 $D_{R,j}\le C'D^{2+\theta}$，加权后可和。(7) 不需控制到任意高能。在 $E\ge C_v R D^3/b_k$，可直接用 Maxwell 界
$\log(1+\|\psi_{R,j}\|^2)\le C_v' R D^3$ 支付尾积分，取 $C_v>C_v'$ 即可。

上述结论没有由固定窗极限证明 (7) 或压强余尾消失。[低能投影的检验](record.md)在检验三次阶时可进一步减少能量范围。
