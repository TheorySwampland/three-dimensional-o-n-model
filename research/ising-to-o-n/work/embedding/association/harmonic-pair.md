# 两个任意定荷组成的反射范数

在三维最近邻铁磁 XY 零场自由极限上使用[单个定荷](harmonic-chart.md)和[反射偶极子](harmonic-fold.md)的记号。空间反射 $\theta$ 可取坐标整面或面对角整面。写 $N_\theta(P)=c(P-\theta P)$，根到其镜像的位移是坐标轴向或面对角向。以下是研究推导。

## 结论

固定整数 $M\ge1$。设沿一列 $R\to\infty$，每个 $1\le j\le M$ 的 $k_j$ 在 $R$ 的任意固定正倍数上可比，即对任意固定 $0<a<b<\infty$，
$$
                    k_j(r)\asymp_{a,b} k_j(R)
                                  \qquad (aR\le r\le bR).           \tag{1}
$$
若 $x,y$ 同侧，二者到反射面的距离以及 $|x-y|$ 都在 $[aR,bR]$，则对任意 $1\le m,l\le M$，
$$
 \boxed{\qquad
        N_\theta(mx-ly)\asymp k_m(R)k_l(R),\qquad
        N_\theta(mx+ly)\lesssim k_m(R)k_l(R).
 \qquad}                                                            \tag{2}
$$
常数可依赖温度、$M,a,b$ 及 (1) 的比较常数。特别 $M=2$ 可以在任意[荷二合格尺度](../../xy-threshold/dormant/residence.md#结论)上用，此时两个相距宏观距离的二荷组成的反射平方范数上界为 $C k_2(R)^2$，允许这两荷异号。

在同一假设下，若同侧三点 $x,y,z$ 到面及两两间的距离均在 $[aR,bR]$，其电荷为 $p,q,r$，$1\le |p|,|q|,|r|\le M$，则
$$
        N_\theta(px+qy+rz)
                  \lesssim k_{|p|}(R) k_{|q|}(R) k_{|r|}(R).         \tag{3}
$$
三点同号时用[同号乘积上界 (2)](harmonic-fold.md#同号的乘积上界)。若两正一负，先对负荷作共同背景，将两正荷分开，再用 (2)，只除以单点反射范数。两负一正同时变号。这里若 $u$ 与 $\theta u$ 相差面对角向 $(d,\pm d,0)$ 或其置换，则
$$
               k_j(2d)\le N_\theta(ju)\le k_j(d)
$$
对正 $d$ 成立。上界用一条坐标轴反射，下界是对 $c(jo-j(2de_1))$ 过 $x_1+x_2=d$ 反射。因此单点反射范数确实可由 (1) 双向控制。

## 反射面上的谱锥

记单位法向的整数代表为 $u=e_i$ 或 $e_i\pm e_j$ 以及其负向。将反射面平移到 $u\cdot x=0$ 后，记向半空间内移动 $u$ 的算子为 $A=e^{-H}$，沿固定整数切向 $d$ 的平移为 $e^{{\rm i}P}$，$P$ 的值取在 $(-\pi,\pi]$。有
$$
                              E\ge c_{u,d}|p|                      \tag{4}
$$
在联合谱支撑上成立。坐标面见[联合谱下界](../../ward/flux/cone.md#联合谱的下界)。说明对面对角整面同样适用的理由。$A$ 的正性用过 $u\cdot x=|u|_2^2/2$ 的反射，此时仍为面对角整面。收缩性及切向酉性和原证明相同。对固定半空间局部词 $F$，$\langle F,A^t e^{{\rm i}kP}F\rangle$ 是两个局部词的相关，对足够大的 $t$ 和 $|k|\le c t$ 可用[任意有界局部插入的分离解析图](../../ward/flux/chart.md#结论)。尤其沿该切向取 $2j$ 阶差分，对 $1\le j\le c_0t$ 有
$$
 \int e^{-tE}|2\sin(p/2)|^{2j}\,d\nu_F
      \le C\|F\|_\infty^2[(Cj/t)^{2j}+4^j e^{-c_1 t}].
$$
此式只需对解析图沿直线取 Cauchy 差分界，$c_0$ 可依赖 $d$。给定 $0<w\le1$，在 $|2\sin(p/2)|\ge w$ 上取 $j=\lfloor\delta wt\rfloor$，$\delta$ 固定充分小，得到该处 $e^{-tE}$ 的积分至多 $C_F e^{-cwt}$。送 $t$ 无穷，再用有理 $w$ 和局部词的稠密性，证得 (4)。零转移谱上约定 $E=+\infty$。

## 反号的归纳

正号上界和反号下界由[折叠比较 (1)–(3)](harmonic-fold.md#结论)成立。以下记
$$
    x=o=0,\quad v=\theta o,\quad y=z,\quad z'=\theta z,\quad
            N_{m,l}=N_\theta(mo-lz).
$$
允许任一指标为零，零指标时只有单点反射范数，$k_0=1$。对总数 $m+l$ 归纳证明反号上界，归纳中距离常数 $a,b$ 可以变成其它固定正数。交换根并同时变号可设 $m\ge l\ge1$。在背景 $(m-1)(o-v)-(l-1)(z-z')$ 使用[两对配对 (4)](harmonic-chart.md#背景下的配对)并对交叉项反射，得
$$
 \begin{aligned}
     N_{m,l}N_{m-1,l-1}
           &\le N_{m-1,l}N_{m,l-1}+B^2,\\
     B&=c(mo-lz-(m-1)v+(l-1)z'),\qquad
     B^2\le N_{m,l}N_{m-1,l-1}.
 \end{aligned}                                                       \tag{5}
$$
若上界不成立，取一列使 $N_{m,l}/[k_m(R)k_l(R)]\to\infty$。由归纳的上界及已证反号下界，(5) 迫使
$$
              B/\sqrt{N_{m,l}N_{m-1,l-1}}\longrightarrow1 .         \tag{6}
$$
这是两个单位反射向量的内积。下面把第二个向量沿切向移动。

选坐标或面对角整数法向 $e$，使 $e\cdot z\le -a'R$ 且 $e$ 不与原法向 $u$ 平行。确实先取 $z$ 最大绝对坐标的反向，若平行再加另一条带号坐标轴，令内积不增。因距离范数等价，$a'>0$ 固定。取有限组中的整数切向 $d$ 使 $u\cdot d=0$ 且 $e\cdot d<0$，例如取 $-|u|_2^2e+(e\cdot u)u$。设 $s\in[L R,(L+1)R]$ 为整数，固定 $L$ 充分大，写 $v_s=v+sd,\ z_s'=z'+sd$。则 $e\cdot v_s,e\cdot z_s'\le-a'R$，且 $z,v_s,z_s'$ 彼此仍相隔固定倍 $R$。过 $e\cdot x=-\lfloor a'R/2\rfloor$ 作新的整面反射 $\vartheta$，单独隔离 $o$。记
$$
               B_s=c(mo-lz-(m-1)v_s+(l-1)z_s').
$$
由新反射
$$
         B_s^2\le C k_m(R)
                       N_\vartheta(lz+(m-1)v_s-(l-1)z_s').
$$
对 $T=-(l-1)z_s'$ 作共同背景，用[同号乘积上界](harmonic-fold.md#同号的乘积上界)分开另外两组同号标签，
$$
 N_\vartheta(lz+(m-1)v_s-(l-1)z_s')
    \le 2^{l(m-1)}
       \frac{N_\vartheta(T+lz)\,N_\vartheta(T+(m-1)v_s)}
            {N_\vartheta(T)}
    \lesssim k_l(R)k_{m-1}(R)k_{l-1}(R).
$$
两个分子都能用归纳，因为 $2l-1<m+l$ 且 $m+l-2<m+l$。$l=1$ 时分母为一。这就给出
$$
              \sup_{LR\le s\le(L+1)R}
              \frac{B_s}{\sqrt{N_{m,l}N_{m-1,l-1}}}\longrightarrow0. \tag{7}
$$

## 把切向移动传回原点

沿子列固定法向和切向。与[单个荷的横移](harmonic-chart.md#横移和解析性)相同，在原反射空间里把第二个向量同时向镜面移近 $b_R=\lfloor cR\rfloor$ 个法向整步，$c>0$ 足够小，使其两个标签到镜面仍有固定倍 $R$ 的距离。以原来的范数作分母，所得向量范数一致有界。分子用归纳在平移后位置的上界，分母用原位置下界。两指标全零时向量为常数一，结论也成立。再作用 $A^{b_R} e^{{\rm i}R\zeta P}$，由 (4) 在固定宽度的水平复带内得到一致有界的解析向量族。

将这一族与第一个单位向量作内积，选取内积的线性槽使函数解析。实格点 $\zeta=s/R$ 的读数正是 (7) 中的比值，零点为 (6)。在复带内取解析子列极限，(7) 使整段 $[L,L+1]$ 上的极限为零，故零点极限也为零，矛盾。于是反号上界成立，归纳完成。
