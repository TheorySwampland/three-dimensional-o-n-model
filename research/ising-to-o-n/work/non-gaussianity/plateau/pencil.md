# 用二元行列式控制三腿读数的远反射

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先取热力学极限。这里加强[三腿远反射 (1)](../reconnect/remote.md#结论)的主项，在带号臂上减去内部配对后，可以保留第三阶对数导数。无需 W、二荷纪录或磁振幅下界。

## 二元实稳定多项式

给二元实稳定多项式 $Z(x,y)$，在 $Z\ne0$ 的实点记
$$
                     g=-\partial_x\partial_y\log Z .
$$
取任意局部对数均可。则
$$
       \boxed{\quad
        g,g_{xx},g_{yy}\ge0,\qquad
                |g_{xy}|\le 2g^2+\frac23\sqrt{g_{xx}g_{yy}}.
       \quad}                                                       \tag{1}
$$
同样适用于二元实稳定多项式的局部一致极限，在非零实点直接传递对数的导数。

由 [Borcea–Brändén，定理 5.4](https://arxiv.org/pdf/math/0607755#page=12)，任意二元实稳定多项式可写成 $\pm\det(C+xA+yB)$，其中 $C$ 实对称，$A,B$ 实对称半正定。这里只用二元结论，不需要四变量的行列式表示，也不需要将 $Z$ 限制为多仿式。常数情形平凡。令
$$
     H=(C+xA+yB)^{-1},\quad U=A^{1/2}HB^{1/2},\quad
     M=A^{1/2}HA^{1/2},\quad N'=B^{1/2}HB^{1/2}.
$$
内积及范数均用实矩阵的 Hilbert–Schmidt 规范。对数行列式给 $g=\|U\|^2$，而
$$
       U_x=-MU,\quad U_y=-UN',\quad M_x=-M^2,\quad M_y=-UU^{\mathsf T}.
$$
所以
$$
      g_{xx}=6\|MU\|^2,\quad g_{yy}=6\|UN'\|^2,\quad
      g_{xy}=2\|UU^{\mathsf T}\|^2+4\langle MU,UN'\rangle .
$$
由 Cauchy 及 $\|UU^{\mathsf T}\|\le\|U\|^2$ 得 (1)。

## 三阶型与目标

记 $z=s^1+\mathrm i s^2$，$V(f,h)=\langle z_f\bar z_h\rangle$。固定非负格点概率 $p$，在实窗变量 $f=0$ 处令
$$
      \mathcal L_p(f)=\log\langle\exp(z_p+\bar z_f)\rangle,\qquad
      S_p=-D^2\mathcal L_p(0),\quad T_p=D^3\mathcal L_p(0).
$$
$D$ 在这一个定义中表示微分。特别
$$
          S_p(f,h)=V(p,f)V(p,h)-\tfrac12\langle z_p^2\bar z_f\bar z_h\rangle .
$$
对实窗 $\delta$ 和非负窗 $h$，
$$
                0\le T_p(\delta,\delta,h)
                     \le C S_p(\delta,\delta)\sqrt{S_p(h,h)} .     \tag{2}
$$
下界用[齐次稳定三阶符号 (2)](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，取固定正源 $p$、负源零，该处证明允许两组非负源互相独立。$S_p$ 半正定。在任意实方向 $f$ 上，沿该方向的一元逼近只有实根，所以
$|T_p(f,f,f)|\le 2 S_p(f,f)^{3/2}$，由根倒数的三次及二次幂和直接得到。见[固定正源的半范数](../reconnect/trace.md#只用非负的固定正荷源)。在 $S_p$ 单位球上极化后恢复单位即为上界，零范数方向由极限处理。

设 $p,\delta$ 都支在 $Q_u=[-u,u]^3$，$u\ge1$，$\delta$ 允许带号，满足
$$
               \|\delta\|_1\le C_0 u,\qquad V(p,|\delta|)\le C_0 .
$$
置
$$
                  Y=z_p^2\bar z_\delta-2V(p,\delta)\,z_p .
$$
取 $D$ 充分大且 $D\ge C_1u$，$C_1$ 为固定充分大常数，$\Theta$ 为距原点 $D/2$ 的坐标镜射加复共轭，$D$ 可取偶整数。取固定非负紧支径向光滑 $f$，在 $0.98\le|x|\le1.02$ 上有正下界，令 $h_D(i)=D^{-2} f(i/D)$，可取[前缀比较](../reconnect/prefix.md)中的球壳。则
$$
          \boxed{\quad
           D\langle Y\,\Theta Y\rangle
               \le C\left[T_p(\delta,\delta,h_D)
                                      +(u/D)^{1/2}\right].
          \quad}                                                    \tag{3}
$$
常数允许依赖 $C_0,f$ 和固定模型。以下实际用到的是环带窗在上述闭环上的正下界。

## 两个分离的局部组

先在任意两处放同样的 $p,\delta$，每份可以整体平移、镜射或作坐标置换。第一份仍以原点为心，第二份记 $p',\delta'$，两中心欧氏距离在 $[D/2,2D]$。置
$$
 \begin{gathered}
        P=\sqrt D\,p,\quad Q=\sqrt D\,p',\quad
        A=\delta/\sqrt D,\quad B=\delta'/\sqrt D,\qquad
        \epsilon=u/D,\\
    Z(x,y;s,t)=
       \left\langle\exp[-\mathrm i(x z_P+y\bar z_Q+s z_B+t\bar z_A)]\right\rangle .
 \end{gathered}
$$
固定 $s,t$ 为实数，关于 $x,y$ 有二元实稳定逼近。确实[两个独立的荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)允许在实稳定变量中先作实平移，$P,Q$ 的方向均非负，未动坐标从上半平面取边界值。实系数由原来的实稳定逼近得到。若 $Z(0,0;s,t)\ne0$，可直接在 $(0,0)$ 用 (1)。

需要一个计入簇衰减的统一解析界。对 $\log Z$ 在四个参数零处的系数，当 $a,b\ge1$，有
$$
        |[x^a y^b s^m t^n]\log Z|
           \le C_2^{a+b+m+n}
                        \epsilon^{1+(m+n-a-b)/2}.                   \tag{4}
$$
证明时先将 $P,Q$ 改成 $\sqrt u\,p,\sqrt u\,p'$，$A,B$ 改成 $\delta/\sqrt u,\delta'/\sqrt u$，即令四份源在各自组的单位下有界。第一组的指数读数 $\mathcal E$ 只含 $p,\delta$，在距原点 $4u$ 的六张坐标面上的反射范数一致有界，参数限于某个固定复圆盘。事实上反射后将全部权取模，按[同号逐次上界](planar.md#每条腿的对数费用)，所得矩母函数至多为正负源二点的指数。组内只付 $V(p,|\delta|)$，跨面付 $u\,O(1/u)$ 及 $u^{-1}\|\delta\|_1^2 O(1/u)$。这些上界也给单组指数的均值在充分小的固定复圆盘内一致接近一。第二组的读数 $\mathcal E'$ 相同。

在这组圆盘上用[远反射衰减 (2)](../../continuity/prediction.md#结论)作用于两组的中心化读数，得
$$
             |\langle\mathcal E\mathcal E'\rangle
                  -\langle\mathcal E\rangle\langle\mathcal E'\rangle|
                                                    \lesssim\epsilon .
$$
实部虚部分别使用即可。取 $C_1$ 足够大，使除以两均值乘积后仍在一的半径 $1/2$ 邻域。对该比值取对数，用 Cauchy 估计，再把四个源的单位换回 $D$，就有 (4)。单组的两个对数均不贡献所取混合系数。特别在下文只令 $s,t$ 增大时，$\sqrt\epsilon\,|s|,\sqrt\epsilon\,|t|$ 仍在上述小圆盘内，系数级数确实计算相应导数，$Z(0,0;s,t)$ 不为零。

## 放大带号的两枚反端

令 $s=t=\epsilon^{-1/4}$。以下 $g$ 如 (1)，导数只取 $x,y$，均在 $(0,0;s,t)$ 计算。记 $\kappa$ 为原零场的联合累积量，幂表示重复标签，置
$$
                 K_6=\kappa(z_P,z_P,\bar z_Q,\bar z_Q,z_B,\bar z_A).
$$
用 (4) 及荷平衡 $a+m=b+n$，有
$$
 \begin{aligned}
      g&=V(P,Q)+O(1),\\
      g_{xx}&=3t^2 T_p(\delta,\delta,Dp')+O(1),\\
      g_{yy}&=3s^2 T_{p'}(\delta',\delta',Dp)+O(1),\\
      g_{xy}&=st K_6+O(1).
 \end{aligned}                                                       \tag{5}
$$
具体地，$a+b=4$ 时 $m+n\ge4$ 的尾在代入后至多付
$C_3^{m+n}\epsilon^{-1+(m+n)/4}$，求和为 $O(1)$。若 $a=3,b=1$，最低项有 $m=0,n=2$，给
$$
     \frac{t^2}2
       \kappa(z_P,z_P,z_P,\bar z_Q,\bar z_A,\bar z_A)
                =3t^2 T_p(\delta,\delta,Dp').
$$
这里 $(-\mathrm i)^6=-1$ 与 $g$ 的负号抵消，$T_p$ 在展开固定正源时有 $1/3!$。$a=1,b=3$ 同理。$a=b=2$ 的常数项即四阶混合累积量，虽按 (4) 只得 $O(1/\epsilon)$，但四点本身及二点积均由 $V(P,Q)^2\lesssim1$ 的常数倍控制，因为全是第一组正端和第二组负端。$a=b=1$ 用 (4) 的余项即得。

于是 (1) 给
$$
          |K_6|\le C\left[
             T_p(\delta,\delta,Dp')+
             T_{p'}(\delta',\delta',Dp)+\sqrt\epsilon\right].
                                                                    \tag{6}
$$
这里已用 (2) 的非负性和算术几何平均。若记第二份的中心化三腿为 $Y'$，则
$$
                        D\langle Y\overline{Y'}\rangle=K_6+O(\epsilon).
                                                                    \tag{7}
$$
确实中心化恰删去任一组内有内部二点配对的分拆。余下的二点块只能跨组，若连 $P,Q$ 则至多常数，若连 $A,B$ 则至多 $C\epsilon^2$。三个二点块的分拆因此为 $O(\epsilon^2)$。四点块配一对 $P,Q$ 时，留下两组各一正一负的四阶累积量，由 (4) 为 $O(\epsilon)$。四点块配一对 $A,B$ 时，另四腿的累积量如上有界。奇块为零，证毕。

## 将远端换成一枚普通正窗

为在 (6) 的第三阶型中保留**光滑**的远端，将[整组平移 (2)](spread.md#整体平移)用于 $Y$。令该平移概率的支撑半径至多 $10^{-3}D$，高度至多 $C D^{-3}$，常数固定即可。反射平方上界是两份独立平移后配对的平均乘常数，逐项可取模后用 (6)–(7)。把第一组总是移回原点，第二组的中心便在半径 $D$ 的 $0.005D$ 邻域内，其分布的高度至多 $C D^{-3}$。再与 $p'$ 卷积仍有该高度，上述环带略加宽后仍在 $f$ 的正下界区，因 $u/D\le1/C_1$。由 (2) 的非负性及第三个变量的线性性，第一项的平均至多 $C T_p(\delta,\delta,h_D)$。先把第二组镜回并移至零同样处理另一项，得到 (3)。
