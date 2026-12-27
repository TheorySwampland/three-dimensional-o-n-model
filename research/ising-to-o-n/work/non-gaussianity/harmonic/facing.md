# 两臂中指定一臂的一访只多一条非负的行

**研究推导，待复核。** 用[相对磁表](../rise/pair.md)的三维最近邻、零场、$N=3,4$、原温度偶周期端点极限、W、宽二荷纪录 $3/2<\rho<2$、严格向外幂及有效图 $q$。用该页的 $D,F,S_i,S_f,d\ell,\alpha=1/\sqrt2,M,Q_s,m_s$。给定两根任意非负弱腿 $U,P$，将 $U$ 对 $F$ 的响应调成一，假设实际质量 $M>0$ 且
$$
     A=\int L_D\,d\mu_{U,P}^q\lesssim M,\qquad
        L_D=T_D/(s^3 b),\quad b=b_s,\quad g=g_s .
$$
例如可用[真面入口](../rise/entry.md#在真面报告上得到两向比较)。不需 $M$ 对两份单臂质量乘积有正比值。

## 结论

记
$$
 h_s(i)=V_q(U,i)/\sqrt g,\qquad
 \lambda_s(i)=\frac{\langle z_U z_P\bar z_i^2\rangle_q}{\alpha b M}.
$$
取共同子列，$h_s$ 强一次收敛到 $h>0$ 几乎处处，$Q_s$ 弱一次收敛到 $Q$，$m=\int Q(\cdot,y)dy$。$\lambda_s\,d\ell$ 的弱测度极限在 $D^\circ$ 的绝对连续部分记为 $\lambda(x)\,dx$。用实可分 Hilbert 空间中的行 $v(x)$ 写
$$
      Q(x,y)=m(x)m(y)-\langle v(x),v(y)\rangle,\qquad
                 q_0(x)=m(x)^2-\|v(x)\|^2 .
$$
这里 $q_0$ 是极限核在一对小球上平均后共心收缩所得的值，未直接取 $Q_s(i,i)$。则存在非负可测函数 $\tau$，使
$$
      2q_0(x)+2\tau(x)\le \lambda(x).
                                                                  \tag{1}
$$
若 $\lambda_s$ 一致可积，(1) 取等。

在[两臂时间 (5)](../rise/double.md#读一处实际双臂时间)中，$\Pi(k,j)$ 是两臂分别从 $U,P$ 到真格点 $k,j$ 的未归一真实配法。将两臂以等概率编号，$k$ 为选中臂的终点，$j$ 为另一条的终点。以 $x,y,z$ 分别记 $i,j,k$ 的空间极限位置。则
$$
 \boxed{\quad
 \frac{\int T_i^1\,d\Pi(k,j)+\int T_i^2\,d\Pi(j,k)}
        {2 b g M}\ d\ell(i)d\ell(j)d\ell(k)
   \ \Longrightarrow\
        \alpha G(x-z)\left[Q(x,y)+
                \frac{\tau(x)}{2h(x)}h(y)\right]\,dx\,dy\,dz .
       \quad}                                                     \tag{2}
$$
这是同窗双臂以自身质量归一后，指定臂在 $x$ 的定标时间、另一臂的实际终点 $y$ 与指定臂的实际终点 $z$。若交换两条外腿得到的两根归一单臂行极限不同，则 $\tau=0$。下文还证明在
$$
                M\gtrsim V_q(U,S_F)V_q(P,S_F)
                                                                  \tag{3}
$$
时总有 $\tau=0$。

## 位置与截断

由[局部高矩](fieldclock.md#全部实参数共用的高矩界)和[近窗比较](../rise/cap.md#局部不等式)有 $m_s$ 一致可积及双臂归一的所有固定阶时间矩。因 $Q_s\le2m_s\otimes m_s$，故有上述弱一次子列。$h_s$ 及单弱腿的一访行用[弱桥的一访](../frame/restart.md#结论)与[正底](../flux/visit.md#一访的正底)。由 $m_s\otimes m_s-Q_s$ 半正定及每个元素的模至多 $m_s(i)m_s(j)$，相同性质传给极限。具体地，以可数个有理盒指标的内积矩阵作 Hilbert 实现，所得向量测度 $\mathbf v(E)$ 满足 $\|\mathbf v(E)\|\le\int_E m$，在可分闭包内按一组正交基逐坐标取密度即得 $v$，$\|v(x)\|\le m(x)$。

以下先只看 $x$ 的一批良好格点。取
$$
  E_s=\{l\le h_s(i)\le L,\ m_s(i),\lambda_s(i)\le L\},
      \qquad B_s=\{h_s(i),m_s(i)\le L\},\quad 0<l<L<\infty .
$$
可再要求 $h_s$ 及其单弱端一访系数和各自极限的误差趋零，损失的格胞体积趋零。即取趋零十分缓慢的门槛，以格胞平均表示一般极限函数。可安排足够大的 $L$，使 $B_s$ 在若干互离内盒有固定正比例。只在 $B_s$ 取普通磁槽，且与 $x$ 保持正法向间隙。用下标 $B$ 记相应的弱极限，例如 $Q_B$ 是 $\mathbf1_{B_s}\otimes\mathbf1_{B_s}$ 截断后的 $Q_s$ 的极限。它有同样的可分 Hilbert 实现，用的是
$$
 \tilde m_B=\lim_{\rm weak}\mathbf1_{B_s}m_s,\qquad
 Q_B=\tilde m_B\otimes\tilde m_B-\langle v_B,v_B\rangle.
$$
记 $e=\lim_{\rm weak*}\mathbf1_{B_s}$，$q_B=\tilde m_B^2-\|v_B\|^2$。在 $e(x)>0$ 的共同 Lebesgue 点，若两槽各用趋近 $x$ 的球上保留格点的均匀概率，先送格距，再缩两个球，所得对角为 $q_B(x)/e(x)^2$。球可在离 $x$ 与半径可比处。只缩一槽、另一槽用固定测试 $u$ 时得 $Q_B(x,u)/e(x)$。

## 一枚真点的两个未知项

给定 $i/s\to x$，使 $h_s(i)\to a>0$，其单臂一访系数有[整张三次表](../flux/triple.md#输入和结论)所需的值，且 $m_s(i),\lambda_s(i)$ 有界。在[逐点磁表](../rise/pair.md#只用一根通常单位的弱端)的记号下，用 $V/a$ 和 $aZ$ 代替 $V,Z$，故
$$
        X=h_s(u)/a,\qquad Y=-K(i,v),\qquad
    P_{VH}=XY^2-2Y,\qquad P_{VB}=XY-1
$$
指方向极限。取有限批有界列的系数聚点，记 $Q_*= \lim Q_s(u,u),\ R=\lim Q_s(i,u),\ \lambda_*=\lim\lambda_s(i)$。有
$$
 \begin{gathered}
  P_{VZ}=Q_*,\qquad
       P_{VZB}=Q_*Y-2R,\qquad
       P_{VZH}=Q_*Y^2-2L_*(u)Y+\lambda_*,\\
  \left(2L_*(u)-4R-\lambda_*X\right)^2
                          \le4\lambda_*(2XR-Q_*).
                                                                  \tag{4}
 \end{gathered}
$$
事实上该页方向界只要求 $\lambda_s(i)$ 有界。两次最高次数的 Rayleigh 比较不变。末表剩余的双线性项对于 $Y\ne0$、$XY\ne1$ 固定时，在第二槽的等值超平面上任意移动必须保持
$$
        (Q_*Y-2R)(XY^2-2Y)\ge (XY-1)P_{VZH}.
$$
所以它只能是 $-2L_*Y$。取关于 $Y$ 的判别式即得 (4)。特别是 $L_*$ 在各列上受 $\lim\int_{B_s}|u|(h_s+m_s)d\ell$ 的固定倍数控制。

### 在原来的两个根上多留一个自由方向

取 $x$ 如上，$a=h(x)>0$。用[靠拢根的角报告](../flux/apex.md#有限方向上同时接近同一份平均)，每球仅用 $B_s$ 所留的位置，球上 $h_s/a$ 的平均绝对偏差在格距极限后任意小。正比例子网的反演照[同侧小球](../rise/bulk.md#同一侧的许多小球)。本段先固定 $L$ 与 $x$，不要求反演常数对 $e(x)$ 一致。取球全在法向一侧，记 $u_*$ 为 $n$ 份球概率的算术平均，使在格距、球数两次极限中
$$
       X(u_*)\to1,\qquad Q_s(u_*,u_*)\to q=q_B(x)/e(x)^2,
       \qquad Q_s(u_*,u)\to Q_B(x,u)/e(x).
$$
另一列 $u$ 是给定有界测试限在 $B_s$。球可逐次选得充分小并充分分离，按前述 Hilbert 密度的平均即可同时取得这些值。以 $u_*/X(u_*)$ 作第一槽右逆，第二槽只需 $Y=1$。报告的两行收缩趋于
$$
         t\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad 0<t<1 .
$$
[实根期望](roottest.md#结论)的有限列中，第一槽均可用相应倍数的 $u_*$ 替换，误差在 $\int_{B_s}|\,\cdot\,|(h_s+m_s)d\ell$ 下趋零，这里两份行都有一致上界。故 (4) 允许在未知表上同样替换。

在解报告后的精确根时，第一槽还可增加
$$
                   u_0=u-X(u)u_*/X(u_*).
$$
具体在[仿射位移](../flux/apex.md#有限方向上同时接近同一份平均)的右端加 $(u_0,0)$（第一槽按该文的符号放入）。这只添一根固定的缩并列，已知表及其用于判符号的方向导数不变。记 $L_*(u_*)\to l_*$，以下 $Q_*[\cdot,\cdot]$ 表相应两次极限。取 $Y=\sqrt{tv}$，$X=2(1-t)Y/(Y^2-t)$，$v>0,\ v\ne1$，置 $w=u_0+Xu_*$。由 (4) 和实根期望，量
$$
   (Q_*[w,w]-tq)(Y^2-t)
       +4tY Q_*[w,u_*]+2t^2 q-2L_*(w)Y-2t l_*+\lambda_*
                                                                  \tag{5}
$$
在 $v<1$ 时非负，在 $v>1$ 时非正。计算即对 (4) 的末表作 $\exp[-t(\partial_X-\partial_Y)^2/2]$。可对子列同时保留可数多个参数，导数判符号沿用[两根间及外面](../flux/anchor.md#在两根之间及外面分别测量)。

先不加 $u_0$。令 $t\uparrow1$ 再从两侧令 $v\to1$，得 $\lambda_*=2l_*-2q$。先固定 $t$ 读 $v=1$ 的极点符号，再令 $t\uparrow1$，得 $l_*\ge2q$，正是[近球检验 (5)](../flux/apex.md#在靠拢的两个根上测量)。现在保留 $u_0$，仍先令 $t\uparrow1$ 再令 $v\to1$。余下 $4Q_*[u_0,u_*]-2L_*(u_0)$ 必为零，故
$$
      \boxed{\qquad
           L_*(u)=2Q_B(x,u)/e(x)+
             \left(\lambda_*/2-q_B(x)/e(x)^2\right)
                  \frac{\int h(y)e(y)u(y)\,dy}{h(x)} .
             \qquad}                                              \tag{6}
$$
括号内系数非负。并未假定 $Q_s(i,u)$ 在给定的格点列上有预定值。

## 回到真实时间

在 (4) 的两槽读双线性项。由[实际配对 (5)–(6)](../rise/double.md#读一处实际双臂时间)得到
$$
 \frac{P_i(u,v)+X_{iv}^{\,u}}{\alpha M}
                      -\lambda_s(i)K(u,v)
           \ \longrightarrow\ 2L_*(u)\lim K(i,v).
                                                                  \tag{7}
$$
$P_i,X$ 用该页未除以 $M$ 的记号，$P_i$ 是直连桥在 $i$ 的时间乘末图的普通磁核，$X$ 只读双臂。此处 $u$ 支在保留网，$v$ 为另一普通窗，也可限于保留网。

对这两个有界测试，有
$$
    \int_D\left|\frac{P_i(u,v)}{\alpha M}-
                   \lambda_s(i)K(u,v)\right|d\ell(i)=o(1).
                                                                  \tag{8}
$$
先取 $u=v\ge0$。对 $R=z_U z_P\sum_i c_i\bar z_i^2/(s^3 b)$，$0\le c_i\le1$，加第三实色 $Z_u$ 的外场。照[角表保持横场配分](residuefield.md#两枚同号标记的整表保持横场配分)，将该处的两枚同号标记改成一枚。仍用[低阶交错](companions.md#一次取出整张低阶表)的同一整函数在正实数上的界，这次只需取线性标记项。由此全部聚点在除去高斯指数后次数至多四，实轴上在零与常数项之间，故只剩常数。所用的普通磁场可以逐格选取 $0\le u\le C$，真空四阶取等由[体积角词](../frame/chamber.md#结论)的一次绝对误差即得。取二阶系数，由第三色两腿只能互配，得 (8) 的有权积分，任意选 $c_i$ 即为一次绝对误差。再作极化及分正负部。该论证在四分量中仍只用了前三色。

为说明逐格结论如何积分，取趋于无穷的一列 $L$，例如正整数，$l=1/L$。在 $I,J,K'$ 三座两两法向互离的内盒上读 $i,j,k$，在 $E_s$ 保留 $i$，在 $B_s$ 保留 $j,k$。以 $\epsilon_L$ 和 $\lambda_L$ 分别记 $\mathbf1_{E_s}$ 和 $\mathbf1_{E_s}\lambda_s$ 的弱星极限。对每个 $L$ 可在同一子列取这些极限及上文所有截断极限。再取两枚支在 $J,K'$ 的连续测试 $u,v$。在 (7) 右边，$\lim K(i,v\mathbf1_{B_s})=\int G(x-z)e(z)v(z)\,dz$，因为留有间隙。

具体可把 $\mathbf1_{E_s}d\ell$ 向前推到位置、$h_s(i)$、单臂一访系数、$\lambda_s(i)$ 及 (7) 左侧的联合空间。各坐标在截断上有界，最后一项用[逐点方向上界](../rise/pair.md#真实相对单位下的方向上界)。任一弱极限的位置边缘是 $\epsilon_L dx$，$\epsilon_L\le e$，故几乎处处可用上述各个 Lebesgue 点。两条单臂行按强一次极限取值。对联合极限支撑中的每个这样的位置和读数，均能选实现列，故可对该列用 (6)–(7)。先对可数稠密测试操作即可。去掉 (8) 的误差，得到 (2) 左侧经三处限制后的极限密度为
$$
   \alpha G(x-z)e(z)
    \left[\frac{\epsilon_L(x)}{e(x)} Q_B(x,y)
     +\frac12\left(\frac{\lambda_L(x)}2
             -\epsilon_L(x)\frac{q_B(x)}{e(x)^2}\right)
                              \frac{h(y)e(y)}{h(x)}\right].
                                                                  \tag{9}
$$
$\epsilon_L=0$ 时取零。圆括号非负。

送 $L\to\infty$。各截断可取嵌套，$\epsilon_L,e\uparrow1$ 几乎处处，因为两行的一次界和 $h>0$。$\lambda_L\uparrow\lambda_{\rm r}\le\lambda$，一致可积时 $\lambda_{\rm r}=\lambda$。又可在同一个 Hilbert 空间取全部 $v_B$ 和 $v$，只须在格点先将同一半正定核 $m_s\otimes m_s-Q_s$ 的两槽各自乘上相应指标，所有交叉块一起取极限，给交叉块作上述 Hilbert 实现。两槽都乘 $\mathbf1_{B_s^c}$，得 $\|v-v_B\|\le m-\tilde m_B$ 几乎处处。$m_s$ 一致可积，故 $\tilde m_B\uparrow m,\ q_B\to q_0$。同样 $Q_B\uparrow Q$。因此 (9) 的密度趋于 (2)，其中
$$
                       \tau=\lambda_{\rm r}/2-q_0\ge0 .
$$
这里没有产生额外的集中部分。各处的实际测量均为限制正测度，故 (9) 的极限密度对 $L$ 不减。未保留的两终点由 $m_s$ 一致可积及双臂二阶矩支付，未保留的标记用[小集矩](layerspread.md#任意集合与任意层)支付，误差随 $L$ 趋零。接近边界与两处同高的贡献按[薄层撤限](../rise/double.md#去掉位置间隙)同样消失。得到 (1)–(2)。

## 两个单臂行及一枚补窗

改用 $P$ 作第一根归一弱端，(2) 左侧不变，$Q$ 和 (1) 所用的 $\lambda_{\rm r}$、$q_0$ 也不变。若 $\tau$ 在正测度集上非零，两条归一行在 $D$ 内必成比例，积分都是一，故相等。

再设 (3)，将 $P$ 也对 $F$ 归一。取内盒上一枚普通光滑非负窗 $Y$，使归一行 $G*Y/\int_D G*Y$ 与第二根归一行不同。这样的窗存在，因正 Yukawa 混合在零点发散，在内区的两处不同位置分别选小窗即可。若原来两行相同，则 $(Y,P)$ 和 $(U+Y,P)$ 两对的归一行都不同。这两对的 $A$ 有界，新增的普通腿部分由[单弱端时间](../frame/restart.md#结论)或[整胞试验](../frame/stay.md#结论)得到。第一对的 $M$ 有正底，由新增部分的一访行强一次收敛到正函数和[直连二访判据](../rise/double.md#结论)；第二对的 $M$ 由原假设已有正底。因此两对均适用 (2)，且都没有附加项。各自乘回实际双臂质量后相减即给原来的一对同一结论。此处需要 (3)，否则相减时可能只剩比两项各自误差还小的质量。

(2) 仍是按两臂等概率编号的一次时间，未指定外腿所占的那一臂，也没有把直连桥的时间排序。
