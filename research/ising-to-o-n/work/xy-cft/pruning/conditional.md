# 隔开固定端后的条件零次谱隙

**固定共形聚点上的推导，待复核。** 用[同域零次谱隙](refill.md)、[多道空环的比较](../modulus/harmonic.md)和[角向表](../interior/guard.md)。外部参数与被重抽的真窗需要隔开，但在热浴中充当中间资料的报告可以紧贴两端。误差用单个有限矩的降阶换来。这里不处理把两端固定参数中的任意一端也改动的费用。

## 三组报告

取参数 $K\ge 2+\log N$。有三组资料 $U,Y,Z$。记 $q$ 为实际联合律，$q_{UZ}$ 等为相应边缘。

* $U$ 为支在半径 $N^{C_0}$ 内的整组私有报告，给定场 $\Phi$ 后的概率核为 $p_\Phi$。允许[角向表](../interior/guard.md#量词)的高斯报告、其固定私有处理、同一几何下的光滑正底表及多项式个位置。只需一方向平移 $P$ 的得分满足
$$
         E\left(\int |P\log p_\Phi|^2\,dp_\Phi\right)^2
                         \le C N^C.                               \tag{1}
$$
  高斯情形给定所有高度后按均值的物理导数计，固定处理和分箱用条件 Jensen。所有有限处理均可从处理前的核作 (1)。令 $V$ 收集确定 $p_\Phi$ 的真磁记录。
* $Z$ 可在与 $V$ 径向交替的若干段内读取真磁记录及私有资料。要求可在每对相邻的异组段间留一只完整空环，空环数及各环对数宽的倒数至多 $K^{C_0}$。其它读数不妨碍这里的边缘。典型情形是 $O(K)$ 段，支撑半径 $O(N)$，各物理隙 $\gtrsim N/K$。
* $Y$ 中可有任意其它报告。只需给定 $\Phi$ 时 $U$ 的私有抽样与 $(Y,Z)$ 独立。若给定 $Z$ 后再引入独立外参数 $R$，即按 $q_{UYZ} q(dR\mid Z)$ 抽样，以下可在所有测试中加这个参数。

在 $L^p(q_{UZ})$ 上取
$$
     J f=E[f\mid Z],\qquad
     D f=E\big[E[f\mid Y,Z]\mid U,Z\big] .
$$
加外参数时所有条件均包含 $R$。则对每个固定 $A>0$ 和 $1<p<t<\infty$，有 $C=C(A,p,t,C_0)$ 及 $m\le \exp(K^C)$ 使
$$
 \boxed{\qquad
          \|(D^m-J) f\|_p\le e^{-K^A}\|f\|_t .
       \qquad}                                                      \tag{2}
$$
可选 $m$ 统一于上述 $Y$ 与外参数。若 $K=N^{o(1)}$，右侧所付的步数为 $\exp(N^{o(1)})$。以下证明还允许 $K$ 是小的固定正幂，只须按 (2) 的明示阈值预算。

## 只在真窗处作比较

先取 $|f|\le1$，略去外参数，令
$$
     \mathcal E=E\operatorname{Var}(f\mid Y,Z)
                          =\langle f,(1-D)f\rangle .
$$
则
$$
     \mathcal E\ge E\,v(V,Z),\qquad
             v(V,z)=\operatorname{Var}_{p_\Phi} f(\cdot,z).
$$
这是再给真场；$v$ 只读 $V,Z$，不读 $Y$。将 $Z$ 改成与 $V$ 独立但边缘不变，用下标 $\otimes$ 表这个测度。对每一固定 $B>0$，有 $C_B$ 使
$$
         \mathcal E\le e^{-K^{C_B}}
           \quad\Longrightarrow\quad E_\otimes v\le e^{-K^B}.       \tag{3}
$$
确实[多道空环 (7)](../modulus/harmonic.md)给实际律相对积律密度低于 $e^{-u}$ 的事件在积律下的概率至多
$\exp(K^{C_1}-K^{-C_1}\sqrt u)$，只要求 $u\ge K^{C_1}$，$C_1$ 可加大。先固定 $u$ 为充分大的 $K$ 的幂，再取 $K^{C_B}>2u$，在其余事件上付 $e^u\mathcal E$。两组中某一组为空时直接使用相同测度。


固定 $z$，置 $\bar f_z=\int f(\cdot,z)\,dp_\Phi$。同[平移与长波变化](refill.md#把长波变化交给私有噪声)，有
$$
  \operatorname{Var}\bar f_z\le C N^C E|P\bar f_z|^2,\qquad
  |P\bar f_z|^2\le v(V,z)\int |P\log p_\Phi|^2\,dp_\Phi .
$$
第一式先用径向正隙将两份支撑平移到相关系数至多一半，再把平移导数积分。此时 $z$ 是固定参数，场律仍为原律。用 (1)、$v\le1$ 和全方差分解，$f_0(z)=\int f(u,z)\,dq_U(u)$ 满足
$$
 E_\otimes |f(U,Z)-f_0(Z)|^2\le C N^C(E_\otimes v)^{1/2}.
$$
再按[多道空环 (6)](../modulus/harmonic.md)将积律送回真实律。相对全部段独立的积律，该页先给正次矩。这里须注意参考律为**每组内部保持原相依**的两组积，故另需下述一步。

设 $\mu$ 为所有交替段分别独立，$\nu$ 为实际律，$a=d(q_V\otimes q_Z)/d\mu$，$k=d\nu/d\mu$。对 $0\le h\le1$ 有
$$
 \nu h\le \|k\|_{1+1/l,\mu}\,(\mu h)^{1/(l+1)},\qquad
 \mu h\le e^u E_\otimes h+\mu\{a<e^{-u}\},
$$
$l$ 为分隔空环数，按需取至少一。每组内部在各自的段间仍有原宽以上空环，故同一处 (6) 的逆尾分别用于两组边缘给
$\mu\{a<e^{-u}\}\le\exp(K^{C_2}-K^{-C_2}\sqrt u)$，$u\ge K^{C_2}$。正矩的对数及 $l$ 都是 $K$ 的固定幂以内。上式先对 $h=\frac14\int |f(u',Z)-f_0(Z)|^2\,p_\Phi(du')$ 使用。给任意 $A'>0$，先取 $u$ 充分大的幂，再取 (3) 的 $B$ 充分大，得到
$$
    \mathcal E\le e^{-K^C}
              \quad\Longrightarrow\quad
    \|f-J f\|_2\le e^{-K^{A'}} .                                  \tag{4}
$$
末步用条件平均为最佳二阶预测。附加 $R$ 时，所用密度不随 $R$ 改变，各积分先加核 $q(dR\mid Z)$ 即可。

$D$ 是自伴正收缩，故对 $\|f\|_\infty\le1$ 有
$$
    \|D^m f\|_\infty\le1,\qquad
    \langle D^m f,(1-D)D^m f\rangle
             \le\sup_{0\le x\le1}x^{2m}(1-x)\le(2m+1)^{-1}.
$$
取大于 $e^{K^C}$ 的步数，用 (4) 得 $(D^m-J)$ 的无穷阶至二阶上盖。用无穷阶收缩将输出换成任意固定的 $p$ 阶，改变 $A'$ 即可。对 $\|f\|_t=1$，在 $e^{K^{A+1}}$ 截断，截断尾部由 $p$ 阶收缩和 $t>p$ 直接支付。再增大 $A'$ 即得 (2)。

## 交错的边流

设 $a=a(U,Z,R)$ 为相对上述参数积律的密度，$J a=0$。有一份 $(U,Y,Z,R)$ 上的有号密度 $b$ 使
$$
 \boxed{\begin{aligned}
       E[b\mid Y,Z,R]&=0,\\
       \|E[b\mid U,Z,R]-a\|_p&\le e^{-K^A}\|a\|_t,\qquad
       \|b\|_t\le2m\|a\|_t .
 \end{aligned}}                                                     \tag{5}
$$
确实取 $g=\sum_{j<m}D^j a$，$b=g-E[g\mid Y,Z,R]$。投影给 $(1-D)g=a-D^m a$。若 $R$ 分若干字，$a\,q_{UZ}q(dR\mid Z)$ 在忘掉其中任一指定字时分别为零，$b$ 的质量也保留各自零边缘。用质量来算，每个核只改动 $(U,Y)$，只用 $Z$ 作参数，不读 $R$。

这里 (2)、(5) 给的是单个有余量的实矩，未给二阶条件算子在所有指定 $Z$ 上的一致谱隙。特别不能将 (5) 中的 $J a=0$ 换为仅在同时忘掉 $U,Z$ 后总和为零。$R$ 与 $(U,Y)$ 的条件积也不能从热浴定义中省掉。
