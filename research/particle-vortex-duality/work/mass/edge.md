# 热力学李杨边在正质量列上的位置和谱权

**条件定理，研究推导待复核。** 沿用[周期磁压强](torus.md)的三维最近邻自由 XY 及临界标准柱曲率界，$\beta_\chi/2\le b<\beta_\chi$。先按 $\ell=\max(1,\lceil1/m_{\rm ax}(b)\rceil)$ 与 $h_*=(\chi(b)\ell^3)^{-1/2}$ 定标。令 $F_L(H)$ 为边长 $L$ 的立方环面在均匀纵场 $h_*H$ 下的每点增压乘 $\ell^3$，$F_\infty$ 是全格同量。用[正测度表示](field.md#实压强与零点)
$$
   F_B(H)=\int_{[0,\infty)} \frac{\log(1+sH^2)}s\,d\lambda_B(s),
               \qquad a_B=\sup\operatorname{supp}\lambda_B,
                       \qquad B=L,\infty .
$$
积分核在零取 $H^2$，空测度的支撑上端约定为零。$a_\infty=(h_*/\alpha_b)^2$，其中 $\alpha_b$ 是[原格热力学李杨边](slit.md)。$a_L$ 是同单位下有限环面最近正虚零点的倒数平方。

## 结论

令 $n=L/\ell$。常数不依赖 $L,b$，有
$$
        \boxed{\qquad
             |a_L-a_\infty|\le C\frac{\log^2(2+n)}{n^2}
                    \qquad(n\ \text{充分大}).
            \qquad}                                                 \tag{1}
$$
若 $a_\infty\ge\eta>0$，则对 $0<d\le\min(\eta/2,1/2)$，
$$
        \boxed{\qquad
         \lambda_\infty([a_\infty-d,a_\infty])
                        \ge c_\eta\,\frac{d^{3/2}}{\log^3(2/d)} .
           \qquad}                                                  \tag{2}
$$
不假定最近的根在体积极限留下原子，也不假定零点密度。这个估计会阻止最近的热力学奇点在后续的正质量缩放中丢失。

## 有限根的原子和线性多项式次数

由[周期相对误差 (2)–(3)](torus.md#结论)，各测度总质量有界，支撑都在同一个 $[0,B_0]$，可增大到 $B_0\ge1$。对每个固定常数 $A>1$，存在 $\epsilon,c>0$，使次数 $k\le\epsilon n$、系数模之和至多 $A^{k+1}$ 的多项式 $P$ 满足
$$
    \left|\int P\,d(\lambda_L-\lambda_\infty)\right|
        +\left|\int P\,d(\lambda_L-\lambda_{2L})\right|
                          \le C e^{-c n}.                           \tag{3}
$$
确实由 $H^{2j+2}$ 系数，$j$ 次幂矩差至多 $(j+1) C^{j+1}e^{-c_0 n}$，取 $\epsilon$ 足够小。以下多项式的系数底数都可预先固定，再选 $\epsilon$。有限环面每个正虚根 $\mathrm i\alpha$ 在 $\lambda_L$ 的 $\alpha^{-2}$ 处贡献 $n^{-3}\alpha^{-2}$，特别有
$$
           \lambda_L(\{a_L\})\ge n^{-3}a_L .                        \tag{4}
$$

比较较高候选端 $y=a_L$ 与 $x=a_\infty$，或 $y=a_{2L}$ 与 $x=a_L$，只需处理 $y>x$。两种比较的 $y$ 都属于有限体积，单根权至少 $(2n)^{-3}y$。取
$$
         P(s)=T_j\!\left(1+(s-x)/B_0\right)^2,
                \qquad j=\lfloor\epsilon n/2\rfloor .
$$
$T_j$ 为第一类 Chebyshev 多项式。$[0,x]$ 上 $0\le P\le1$，$P(y)\ge c\exp(c j\sqrt{y-x})$。由三项递推，系数模之和至多为次数的固定指数，与 $x$ 是否很小无关。由 (3)、(4)，
$$
             (2n)^{-3} y\, e^{c j\sqrt{y-x}}\le C.
$$
若 $y\le n^{-2}$ 无需估计，否则取对数得 $y-x\le C\log^2(2+n)/n^2$。这给 $a_L-a_\infty$ 的上界和沿倍增的 $a_{2L}-a_L$ 上界。固定 $b,L$ 后沿二幂迭代，误差可和且总量不超过首项固定倍数。由 (3) 各固定矩收敛和共同紧支撑，$\lambda_{2^jL}\to\lambda_\infty$，故 $a_\infty\le\liminf_j a_{2^jL}$。这证明 (1) 的反向，未把弱收敛直接当作端点收敛。

## 在端点附近保留一个平台

令 $a=a_\infty\ge\eta$。选整数 $L$ 使
$$
            D d^{-1/2}\log(2/d)\le n
                        \le D d^{-1/2}\log(2/d)+1 ,
$$
$D$ 为充分大的固定数。由 (1) 可要求 $|a_L-a|\le d/16$。下面取 $0\le P\le1$ 于 $[0,a]$，使 $P(a_L)\ge1/2$，$P$ 在 $[0,a-d]$ 至多 $\epsilon_1 n^{-3}$，并满足 (3)。$\epsilon_1>0$ 可按 $\eta$ 预先指定。若 $a_L>a$，还须保证 $P$ 在 $(a,a_L]$ 非负。

取 $b_*=\max(a,a_L)$，用 $s=b_*-B_0(1-\cos\theta)$ 将 $[0,b_*]$ 映到 $|\theta|\le\pi/2$ 的一部分，以偶三角多项式构造。$s=a_L$ 距 $b_*$ 至多 $d/16$，而 $s\le a-d$ 时距 $b_*$ 至少 $d$。故可选只依赖 $B_0$ 的 $c_1<c_2$，使前一处 $|\theta|\le c_1\sqrt d$，后一段 $|\theta|\ge c_2\sqrt d$，由 $2\theta^2/\pi^2\le1-\cos\theta\le\theta^2/2$ 即可。取介于两者中点的对称弧指示函数，与圆周上的概率密度
$$
       K(\theta)=C_{r,l}
            \left|\frac{\sin(r\theta/2)}{r\sin(\theta/2)}\right|^{2l},
      \qquad r=\lceil C_* d^{-1/2}\rceil,\qquad
             l=\lceil C_{\eta,*}\log(2/d)\rceil
$$
作卷积。常数 $C_*$ 足够大时，在 $|\theta|\ge (c_2-c_1)\sqrt d/2$ 的主值区间上，括号内至多 $1/2$。在 $|\theta|\le1/(r\sqrt l)$ 上其 $2l$ 次幂有固定正下界，故归一后的相应尾质量至多 $C r\sqrt l\,4^{-l}$。卷积落在 $[0,1]$，在所需两段分别距一和零至多此数。

卷积是次数至多 $l(r-1)$ 的偶三角多项式，Fourier 系数有界，以 $T_j(1+(s-b_*)/B_0)$ 写回 $s$，得到所需的 $P$。可以在 (3) 中用次数上限来控制系数。常数次序可先给 $D$ 留作大参数，取 $C_{\eta,*}=C_\eta(1+\log D)$ 使尾质量至多 $\epsilon_1 n^{-3}$，再选 $D$ 充分大使 $l(r-1)\le\epsilon n$ 并满足上述端点精度。这样 $P(a_L)\ge1/2$。由 (3)、(4)，
$$
    \lambda_\infty([a-d,a])
       \ge \frac{a_L}{2n^3}-C\epsilon_1 n^{-3}-C e^{-cn}
       \ge c_\eta n^{-3}.
$$
末步先选 $\epsilon_1$ 小，再令 $D$ 足够大，即得 (2)。

## 正质量缩放后无端点逃逸

采用[实际磁压强](field.md)的任意正质量磁聚列 $0<c_0\le Rm_{\rm ax}(b_R)\le C_0$。令 $\Lambda_R,\Lambda$ 为该页 $\Psi_R(H),\Psi(H)$ 的李杨测度，使用 $h_R(1)=1/(R^3v_R)$，令 $s_R,s$ 为各自的支撑上端。则
$$
             \boxed{\qquad
            s_R=(R^3v_R\,\alpha_{b_R})^{-2}
                         \ \longrightarrow\ s .
                    \qquad}                                        \tag{5}
$$
在此处仍用柱曲率条件。特别是原格热力学李杨边乘 $R^3v_R$ 趋于极限状态方程的最近虚场半径，允许为无穷。若极限磁场非高斯，按[四阶识别](field.md#非线性和四阶和)有 $s>0$，且 (2) 型下界传到 $\Lambda$。

确实，按 $b_R$ 取 $a_\infty,\ell$，令
$$
               q_R=\frac{\chi(b_R)\ell^3}{R^3 X_R}\le C .
$$
直接换压强单位，$\Lambda_R=(R/\ell)^3 q_R (s\mapsto q_R s)_*\lambda_\infty$，故 $s_R=q_R a_\infty$。沿任一 $s_R\to s'>0$ 的子列，$q_R$ 和 $a_\infty$ 都有固定正下界。因而 (2) 在新单位下也成立。对任一小固定 $d>0$，充分大 $R$ 后 $[s_R-d/2,s_R]$ 包含在 $[s'-d,s'+d]$ 中，在后一个闭集用弱收敛便得极限质量下界。再用 $s\le s'$，得 $s=s'$，同时给出 $[s-d,s]$ 上的下界。若 $s'=0$ 则上端为零自动传递。由[磁场无零带 (8)](zero.md#实际正质量列)有紧性，完成 (5)。

例如在 $s>0$ 时，将极限压强写为 $f(x)=\Psi(\sqrt x)$ 并沿实轴从 $x=0$ 延至 $-1/s<x<0$。由正测度有
$$
     -f''(x)=\int\frac{u\,d\Lambda(u)}{(1+xu)^2}
             \ \gtrsim\ \frac{(1+xs)^{-1/2}}{\log^3(2/(1+xs))}
                 \qquad (x\downarrow-1/s).
$$
只需保留距上端 $O(1+xs)$ 的质量。故所读确为不可解析越过的端点，未给出精确奇性指数。
