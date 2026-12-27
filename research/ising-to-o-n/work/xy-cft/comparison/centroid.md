# 同体积首根簇的一阶检测

**固定共形磁聚点上的推导，待复核。** 接[首根次序](order.md)。第一实分量 $X$ 取单位距离二点为一。

在[根梯度单射](../modulus/detect.md)的固定字母条件下，记 $\dim\mathcal E_3=r$，取[参照二点扣除](../isolation/insertion.md)的响应 $\mathcal V_z$。内部只需两色带号置换不变。

存在 $r+1$ 张同层[半数格胞图](order.md#原格试验) $A_0,\ldots,A_r$，小圆 $\Gamma$ 及整数 $m\ge1$，使各图的 $H_A(w)=E e^{tX(A)},\ w=t^2$ 在 $\Gamma$ 上无根，首根在圈内，内部按重数共有 $m$ 个根。记它们的平均为 $s_A$，则

$$
 \boxed{\quad z\longmapsto
           \left(\frac{\dot s_{A_i}}{s_{A_i}}
                    -\frac{\dot s_{A_0}}{s_{A_0}}\right)_{1\le i\le r}
         \text{ 为实线性同构},\qquad
 \dot s_A=-\frac1{2\pi\mathrm i m}\oint_\Gamma
                \frac{\mathcal V_z H_A}{H_A}\,dw .\quad}            \tag{1}
$$
这是固定场的一阶结论。没有判定邻近的实际首根是否分裂，也未证明格距差商与 (1) 对接时具有均匀余量。

## 主窗

先用 $D$ 内 $0\le B<1,\ \int B=1/2$ 的光滑紧支窗，选首根重数 $m$ 最小的一扇。其首根记为 $\rho$，用 $Q_B,T_B$ 如[缩窗式](order.md#用一枚小窗区分维数)。

因 $\int B(x)\operatorname{Res}_\rho Q_B(x)\,dx=2m$，可取一枚内点使留数严格正。在该点挖充分小的光滑孔并恢复总量。由 $B<1$ 有余量。小圈内根数不变，最小性使这些根仍重合，所选点的留数仍正。确实分子带一条点腿时，挖孔的误差在复紧集上一致趋零，点腿直达孔只付 $O(l^{3-2\Delta})$，$l$ 为孔径。

修正后仍记为 $B$，原点移至孔心，$\Gamma$ 只包围首根。取 $B$ 的一个小邻域，先只用上述定质量光滑窗，此时根数不变且仍是同重数的首根。

## 常数相对斜率

设 $z$ 使 $\dot s_C/s_C=c$ 在这一邻域为常数。按[伸缩的变分](../isolation/insertion.md#冻结伸缩指数)，对 $C=B$ 及 $C(x)=b^3 B(bx)$、$b$ 近一比较，有 $\dot\Delta=0$。再将场的单位作一阶改变，令
$$
        \delta H_C=\mathcal V_z H_C + c w H'_C .
$$
这相当于磁场乘 $1+c\theta/2$ 后取 $\theta$ 导数，故 $\delta s_C=0$，二点系数的导数为 $c$。由源的齐次性，允许附近任意总量。

用 $T^0_A$ 表不除二点常数的远腿，$Q_B$ 表局部腿。独立反号使横色外腿为零，互换使减项为标量。[长球带两端减项](../isolation/insertion.md#长球带的两端同时减项)适用于单色。

取避零弱源，缩窗 $A_l(x)=l^{\Delta-3}A(x/l)$ 投入孔内。有
$$
   l^{-\Delta}\log\frac{H_{B+A_l}}{H_B H_A}
          \to w\,T^0_A(w) Q_B(0;w)/C_X .
$$
$C_X=1,\ \delta C_X=c$。这在 $\Gamma$ 及零附近对 $\delta$ 也成立，常数单位项直接用 $w$ 的全纯导数。

先给 $A$ 乘小正数再全纯继续。$\Gamma$ 内无弱源根，故对上式取 $\delta$ 再围道积分为零。记 $R=\operatorname{Res}_\rho Q_B(0)>0$。于是
$$
  0=\rho R\,\delta T_A^0(\rho)
       +\operatorname{Res}_\rho
          \big(w T_A^0(w)(\delta Q_B(0;w)-c Q_B(0;w))\big).
$$

此后照[次数多项式](../isolation/grading.md#高极点只留下一个次数多项式)，因 $\delta Q_B$ 极点阶有限，按小源振幅展开得 $\delta T_A^0=P(E)T_A^0$，$E=w\partial_w$。由反演及平移，对分离点极化再积分，得 $\delta Q=P(E)Q$ 及 $\delta\log H=P(E-1)\log H$。此时 $\dot\Delta=0$，无接触，故反演权及固定腿的恢复均可直接使用。

再对两团式在零附近用 $\delta$，使 $P(E-1)$ 穿过 $w$。取小源为 $B$ 的反演乘自由振幅，比较两阶，和[原次数论证](../isolation/grading.md#两团再用一次)只差 $1/C_X$ 的导数，
$$
    P(i+j)=P(i)+P(j)-c\qquad (i,j\ge0).
$$
因 $R>0$ 及方向测度正性，比较的系数都不为零。因此 $P(\xi)=d\xi+c$，
$$
                  \delta H/H=d\,w H'/H+(c-d)\log H .
$$
取 $H_B$，亚纯函数导数的留数为零，故 $c=d$。再由 $\delta s_B=0$ 得 $d=0$。所以纯 $X$ 的变分全零，[单色检测](../screening/discrete.md)给 $z=0$。

## 改成半数格胞

已知对上述光滑窗，相对斜率之差分离 $\mathcal E_3$。固定 $A_0=B$，另取 $r$ 扇即得可逆矩阵。换成同层格胞时，需 $\dot H$ 在 $0\le f\le1$ 的弱星逼近下收敛，不能只对 $\dot\Delta=0$ 的标记换窗。

在[指数窗的挖孔](../isolation/insertion.md#指数窗和孔的极限)中，除了单腿主项，所有余量只需窗的一致上界。把 $F_{>8l,y}$ 恢复为 $F=e^{tX(f)}$，先对插入处 $y$ 积分。对 $l<|x-y|<2l$，不移动 $f(x)$，将 $E[X(y)F]$ 换成 $E[X(x)F]$。

删去 $x$ 周围半径 $\sqrt l$ 的窗，由 Wick 配对各付 $C l^{(3-2\Delta)/2}$。删后在半径 $\sqrt l/2$ 球内放点，球面态变化不超过 $C l(\sqrt l)^{-1-\Delta}$，由反演二点求导。球外词的范数由普通二阶矩控制。两种费用均有正幂，原参照扣除仍精确消去主项。

固定正孔径时每阶系数都是可积核的积分，直接对窗用弱星逼近。由前段一致尾界和复紧集上界，先逐阶再恢复整函数，$\Gamma$ 上的积分遂连续。按[同体积舍入](order.md#从次序取到开集上的幂关系)在同一充分细层替换有限组窗，所得矩阵仍可逆，得 (1)。若 $r=0$，任一固定图与其首根小圆即够。

## 可取简单首根

由[同体积简单性](../hitting/simple.md)，主窗可取 $m=1$。挖孔及弱星逼近后仍用原小圆，故 (1) 可全部改为简单首根的相对斜率。沿任一实现列按共同单位，充分晚时各图圈内仍仅有一根，与其余根有共同正距离。
