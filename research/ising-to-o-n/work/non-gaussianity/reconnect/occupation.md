# 任意条同根远臂在内尺度的平均占用

**研究推导，待复核。** 取[任意条远臂的平均核](every.md)的 W、三维最近邻周期磁化率端点 $\beta_*$ 和固定 $N\ge3$。两尺度 $L,R$ 为 $p$ 时间纪录，$R/L\to\infty$，内端另有 $1<\rho<3/2$ 的可积纪录。这里进一步要求内端为牛顿核 $G(x)=1/|x|$，以及
$$
                        \liminf b_L/g_L>0,\qquad C_m>0 .
$$
外端不必在牛顿平台，不要求 $R g_R/(L g_L)$ 有正下界。仍取 $\Pi_{m,k}$ 及质量 $d_k$，$0\le k\le m$，$d_k\to C_m$。$k$ 臂到外端 $w$，另外 $m-k$ 臂到内端 $u=v_L(l)$，选 $l$ 使 $p_l(0)=(G l)(0)=1$。以 $E_k$ 读归一概率。所有臂的总实际时间为 $T_i$，记 $m_L=L^3 b_L$ 和
$$
                    L(v)=m_L^{-1}\sum_i v(i/L)T_i .
$$

## 结论

按格盒常值延拓，对每个固定有界盒 $D$ 有
$$
     \boxed{\qquad
       \frac{E_k T_i}{b_L}\ \longrightarrow\
           \alpha G(x)\big[(m-k)p_l(x)+k\big]
                              \quad\text{于 }L^1(D),\qquad
                       \alpha=1/\sqrt2 .
            \qquad}                                                 \tag{1}
$$
即占用的一阶均值按终端数相加，等于 $m-k$ 份有限端参考时间加上 $k$ 份无穷端参考时间。绝对值在路径平均后读取。对有界盒还给出 $L(\mathbf1_D)$ 的一致小正指数矩。对于 $m=2$，本式包含两条远臂，不依赖[两端同振幅](../arrival/switch.md)的假设。这里只识别占用第一矩。

## 至多一枚外窗时的时间及横色界

先记录不需牛顿性的固定阶增长。给定支在 $D$ 的格点表 $|v_i|\le1$，令 $\lambda_i=\mathbf1_{\{i/L\in D\}}/m_L$。在读完臂的余图上取含半径实色 $Y$，垂直于端点所用平面。置
$$
       D(v)=m_L^{-1}\sum_i v_i\big(Y_i^2-(1-T_i)/N\big),\qquad
               U(v)=D(v)-L(v)/N .
$$
下文 $L(v)$ 也允许直接用格点表 $v_i$。对每一固定 $m$ 有
$$
 \begin{aligned}
           \|D(v)\|_p&\le C p&& (0\le k\le m),\\
           \|L(\mathbf1_D)\|_p&\le C p&& (k=0,1),\\
           \left\|\sum_i\lambda_i Y_iY'_i\right\|_p
                       &\le C p&&\text{任意两组独立抽样}.
 \end{aligned}                                                       \tag{2}
$$
$p$ 在 (2) 中为任意 $p\ge1$ 的矩阶。$m_L\asymp L^3 g_L$。

前后两项用[剩余横色的抽取 (9)](window.md#固定一组相邻环)和[矩阵重叠](overlap.md)。$D(v)$ 带号时可在平面展开后取窗的模。中项要在每个偶次矩中把 $n$ 枚有编号的时间标记放到各条臂上。沿每臂从根走起，根为正荷，首枚标记为负二荷，后面按次序交替。末端在标记数为偶时为负，奇时改为正。这样每个分段都有一正一负，在[时间切口](../traceaxis/active.md#普通链的绝对时间)中对应一条真实开放链。故 $n$ 次矩乘回 $d_k$ 后至多为
$$
     2^n\sum_{\epsilon\in\{\pm\}^m}
        \left\langle z_O^m
            \prod_{j=1}^m z_{b_j}^{\epsilon_j}
              \left(\sum_i\lambda_i\operatorname{Re} z_i^2\right)^n
                      \right\rangle .                              \tag{3}
$$
这里 $O=\delta_o/\sqrt{g_L}$，每个 $b_j$ 为 $W=\sqrt{g_L}w$ 或 $U=\sqrt{g_L}u$，上标表示取 $z$ 或 $\bar z$。切开后的每个编号路径方案都出现在相应非负平面展开中。给出分段接合和根标签，从根的编号端循链并在每个二荷处接回即可读出各标记所在的臂和先后，故不再乘 $n!$。每个标记有两枚同号标签，可固定一枚为进入端，另一枚为离开端。$2^n$ 补偿实部展开的分母。允许同点多枚标记，时间单纯形也按编号次序切开。

(3) 中至多一枚 $W$，故虽有末端改号，也不会付 $G_{\rm lat}(W,W)$。$2m$ 枚特殊标号直接相接时均付常数，根端始终同号。与[特殊标号的抽取](hermite.md#三张表的初等矩界)相比，窗可含原点。为此对每枚特殊权 $a=O,W,U$ 用
$$
           h_a(i)=G_{\rm lat}(a,i)/\sqrt{g_L}
                \le C_D\left[1+\left(\frac L{1+|i|}\right)^\rho\right].
$$
它们在 $L^{-3}$ 计数下有一致二阶界。两个标号从同一因子抽出时付 $\sum_i\lambda_i G_{\rm lat}(a,i)G_{\rm lat}(b,i)\le C$。只抽出一枚时留下的磁窗有一致二矩，因为定标磁核在盒内的算子范数有界，窗的定标二阶范数有界。再用非负单轴窗的同窗矩界给任意固定高矩。剩余完整因子在真空上用[无迹二次场界](../../large-charge/tensorpressure.md)或[两表重叠](overlap.md)，两者均付 $C n$ 的 $n$ 阶范数。总抽取次数至多 $4m$，损失 $C_m'{}^n$，即得 (2)。

同一估计对一枚非负时间标记只需把标记拆为两枚平面标签，将全部固定标签配对，因而
$$
         \frac{E_k T_i}{b_L}
              \le C_D\left[1+\left(\frac L{1+|i|}\right)^{2\rho}\right]
                                    \qquad (k=0,1).                 \tag{4}
$$
也可直接在 (3) 取 $n=1$、$\lambda=\delta_i$；此时展开仍非负，任一完整项中同号的两枚标记腿都必须接向其它标签。

## 正时间指数与仿射均值

在原图上只加横向的负二次场 $-Nt\sum_i\lambda_i Y_i^2$，$t\ge0$。令
$$
      A_k(t)=d_k\,E_k\exp\{t L(\mathbf1_D)-Nt D(\mathbf1_D)\} .
$$
这正是带场读数乘与 $k$ 无关的常数。由[负源二阶判别式](every.md#对远端的条数取二阶差)和条件 Jensen，
$$
    A_k(t)^2\ge A_{k-1}(t)A_{k+1}(t),\qquad
                     A_k(t)\ge d_k E_k e^{t L(\mathbf1_D)} .
$$
在 $k=0,1$，(2) 给固定小 $t>0$ 的一致上界。其余逐项使用 $d_k\gtrsim1$ 即得，故 (2) 中项也扩展到全部 $k$。

对任意支在 $D$ 的 $|v_i|\le1$，现取高斯实横场 $\sqrt t\,\xi$，$\xi$ 协方差为 $\operatorname{diag}\lambda$，并在每点增加
$$
              -\tfrac t2\left(\lambda_i\mp v_i/m_L\right)Y_i^2 .
$$
二次项仍非正。对判别式作高斯平均，与[一般二阶差 (2)](every.md#对远端的条数取二阶差)相同，得到
$$
 \begin{aligned}
   d_{k-1}d_{k+1}\ E_{k-1,k+1}e^{t H_\pm}
       &\le d_k^2 E_{k,k}e^{t H_\pm},\\
       H_\pm&=\sum_i\lambda_i Y_i Y'_i
                             \pm \tfrac12(U(v)+U'(v)).
 \end{aligned}
$$
已在两侧减去同一确定常数。按 (2) 和时间指数上界，余项为 $O_{L^1}(t^2)$，对这些 $v$ 一致。先送格距再送 $t$ 到零，两种符号都可用，且给定路径后 $D(v)$ 的条件均值为零。由此
$$
       \sup_{|v|\le\mathbf1_D}
       | E_{k-1} L(v)+E_{k+1}L(v)-2E_k L(v)|\longrightarrow0 .
                                                                    \tag{5}
$$
这是所需的一阶范数意义的仿射关系，不用先求出多条弱臂的热核。

## 前两个均值

取 $i/L\to x\ne0$，$T=e_Y e_Y^{\mathsf T}-I/N$。用 $S_k=z_O^m\bar z_W^k\bar z_U^{m-k}$，平面方向 $v=(e_1+\mathrm i e_2)/\sqrt2$。由横色不能接入臂及余图单点旋转，
$$
               \frac{d_k E_k T_i}{b_L}
            =-\frac{N g_L}{2 b_L m!}
                         \langle S_k\,\Phi_i^{\mathsf T}T\Phi_i\rangle .
                                                                    \tag{6}
$$
这里 $T_i$ 是实际时间，与矩阵 $T$ 区分。用[内点位势](../paint/shift.md#位势的局部性)及[一枚远腿的导数](pair.md#结论)，内磁源取 $H=s\bar v\,l$。$U$ 可换成 $[l]_L$，其比例趋一。第二处的无迹矩阵先用零向量平方线性展开。因
$$
          v^{\mathsf T}Tv=\bar v^{\mathsf T}T\bar v=0,\qquad
                       v^{\mathsf T}T\bar v=-1/N ,
$$
两点公式只余单线系数
$$
                   c_1(0,x;m,2)=2m C_m C_2 G(x)
$$
由[所有单线系数](../paint/star.md#结论)确定。没有远腿时，$s^m$ 系数为 $-c_1 p_l(x)/N$。一枚远腿时，远方向 $\omega=\bar v$，直接项为零，按 (1) 的位势导数取 $s^{m-1}$ 系数得到
$$
                     -c_1\big[(m-1)p_l(x)+1\big]/N .
$$
乘回 $m!$ 和 $(m-1)!$，代入 (6)。由 $d_k\to C_m$、$C_2=\lim\alpha b_L/g_L$ 及[牛顿平台](../plateau/selector.md)，恰得 (1) 的 $k=0,1$。对移动位置均成立，故离开原点的紧区上一致。由 (4) 放回根附近，再由 (5) 逐个恢复其余 $k$，即得 (1)。
