# 由三条共表臂的一访读取真实三荷的混合价格

**研究推导，待复核。** 先取有限零场铁磁球面，$N\ge3$，采用[真实增量](increment.md#增加一根外腿)的 $A_{k,x},\gamma_x=\gamma_{3,x}(f)$。除另有说明外，点腿不放大且包含本图半径，$f,W$ 为任意两枚非负窗腿。所有指定配法按[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)取质量，一条 $i\to j$ 桥的单位为 $V_q(i,j)$。

## 两根极点间的比较

固定 $x,y$，令
$$
 X=z_x,\quad Y=\bar z_y,\quad U_h=s^1_h+\mathrm i s^3_h,
 \qquad H=X^2Y^2,\qquad [P]=\langle HP\rangle_q/\langle H\rangle_q .
$$
假设 $\langle H\rangle_q>0$。三种颜色互配的因子是 $1,1/2,1/2$，任一种自配为零。置
$$
   L(h,k)=[U_h U_k],\quad a_x(h)=[X U_h],\quad a_y(h)=[Y U_h],
                       \qquad D=[X Y] .
$$
写
$$
   [\exp(tU_f)]=1+\tfrac12L(f,f)t^2+\tfrac1{24}[U_f^4]t^4
              =(1+\lambda_1 t^2)(1+\lambda_2 t^2),
              \qquad \lambda_1\ge\lambda_2\ge0 .
$$
由[共纵轴零方向](../blocktilt/diamond.md#四个标签的平方根)的稳定性及无自配，分解成立。则
$$
   \boxed{\qquad
       \lambda_2 a_x(f)\le [XU_f^3]/6
                  \le(\lambda_1+\lambda_2)a_x(f).
       \qquad}                                                     \tag{1}
$$
事实上 $[X\exp(tU_f)]/[\exp(tU_f)]$ 是实奇的右半平面正实部函数（允许为零），因在 $H$ 背景上对新增标签取对数导数，或给第一式再加一枚可选标签后读它的根。非负实部在虚轴上只允许简单极点，留数实非负；在无穷远至多一次，斜率非负。故有
$$
         a t+\sum_{j=1,2}\frac{r_j t}{1+\lambda_j t^2},
                                \qquad a,r_j\ge0 .
$$
重根时合并相同分母，零根不列入和。比较乘回以后一、三阶项得 (1)。

以 $\mathbb P_x$ 表三条 $x\to f$ 的共表概率，总质量归一前为 $A_{3,x}(f)$。$T_y^1$ 是第一条在 $y$ 的原始时间。则有
$$
 \begin{aligned}
     \langle H\rangle_q\,a_x(f)
            &=3 A_{3,x}(\delta_y,\delta_y,f),\\
     \langle H\rangle_q\,[X U_f^3]
            &=\tfrac92 A_{3,x}(f)\,\mathbb E_x T_y^1,\\
     \langle z_x^3\bar z_y^2 z_f\bar z_f^2\rangle_q
            &\le 12 A_{3,x}(f)\,\mathbb E_x T_y^1+
                            12 V_q(f,f) A_{3,x}(\delta_y,\delta_y,f).
                                                                    \tag{2}
 \end{aligned}
$$
首式用 $U_f$ 只有一半能接 $x$。次式中 $x,y$ 间恰有一条边，保留的配法数为 $3\cdot2\cdot3!$，每个因子 $2^{-3}$。指定一条这样的边，以邻接的 $y\to f$ 接回去，就是在一条 $x\to f$ 上切一次。末式中正 $f$ 或接 $y$，或接负 $f$。第一类有 $2\cdot3!$ 种配法，后一类先[剥取指定普通对](../larger/ordinary.md#背景与普通响应)，有两种选择。

## 在有效图上

取[有效尺度](../frame/baseline.md#如何取有效尺度极限)的三维最近邻三四分量、偶周期磁化率端点原温度周期热力学极限、W、$3/2<\rho<2$ 宽纪录和严格向外幂。$q$ 为旧路后的合格表。沿用 $b=b_s,g=g_s$，不要求 $b/g$ 有正底。取两座第一坐标互离的固定内盒，$x,y$ 分居两盒。$f$ 是非零非负光滑磁窗，含 $s^{-3}/\sqrt g$。写
$$
              \beta_x(y)=\mathbb E_x T_y^1/b .
$$
在这两个盒的所有位置有
$$
 \boxed{\qquad
    A_{3,x}(\delta_y,\delta_y,f)
             \lesssim A_{3,x}(f)b\,\beta_x(y),\qquad
    a_x(f)\asymp\gamma_x\beta_x(y) .
       \qquad}                                                     \tag{3}
$$
确实 $\langle H\rangle_q\asymp b^2,\ A_{2,x}(f)\asymp b$。分离位置的 $L(f,f),[U_f^4]$ 各有正底和上界，由[三色磁槽的一、二荷情形](../fock/prism.md#结论)及[平面角词](../frame/chamber.md#结论)即可。具体地 $U_f$ 各腿只能接两处真点。按实磁腿的第一色展开并把所需项放到平面中，或沿[两处的磁源多项式](../fock/majorant.md#两处表与极化)读取。若 $f$ 穿过中心，$[U_f^4]$ 中全部臂通窗，正比于两处同号二荷配四窗。$L(f,f)$ 只剩两种真实次序，用平面词 $\langle H z_f\bar z_f\rangle_q$ 即得上界。下界均可将每枚 $f$ 缩在远离两处高度的同一正窗，按有限组分盒选择。故 $\lambda_2$ 有固定正底，代入 (1)–(2) 即证。这里 $\beta_x(y)$ 仍以三臂本身的任意小质量归一。

## 一根弱端时的两点上界

回到有限图，$W\to f$ 用未归一的 $\nu$，$p$ 为这条桥的末图，$r_i=V_p(i,f)$，$R_p(x,y)=\langle z_xz_y\bar z_f^2\rangle_p/2$。$T_{x\to y}$ 按两枚原始停留切口的次序计时，$x\ne y$。有
$$
 \begin{aligned}
   \int T_xT_y\,d\nu&=\langle H\rangle_q L(W,f),\\
   3\int (T_{x\to y}+\tfrac12 T_{y\to x})r_x\,d\nu
                  &=\langle H\rangle_q[XU_W U_f^2],\\
   \tfrac{27}4\int T_xT_y R_p(x,y)\,d\nu
                  &=\langle H\rangle_q[XY U_W U_f^3].
 \end{aligned}                                                     \tag{4}
$$
首式照[末图的弦](../axispair/chord.md#有限图比较)。第二式给 $W$ 接 $x$ 时有 $3\cdot 2\cdot 2\cdot 2$ 份配法，接 $y$ 时只有一半，每份因子 $2^{-3}$。末式两个次序各有 $3^2\cdot2\cdot3!$ 份，每份因子 $2^{-4}$。保留一种配法后均按原始时间合并。

设 $u_x,u_y>0,Z\ge1$ 满足
$$
   L(f,f)\le1,\quad L(W,f)\le Z,\quad
   a_i(f)\le u_i,\quad a_i(W)\le Z u_i\quad(i=x,y),\qquad
                              D\le u_xu_y .
$$
那么 (4) 中两份带权的右端各至多为
$$
                C\langle H\rangle_q\, Z u_x,\qquad
                C\langle H\rangle_q\, Z u_xu_y.                     \tag{5}
$$
两处 $L$ 的常数可同时放大任意固定倍。确实给 $X,Y,U_W,U_f$ 的可选标签分别除以 $u_x,u_y,Z,1$，每枚 $f$ 独立标号。$H$ 背景的一次截断式同取一个变量，系数非负，实偶右半平面稳定，二次系数有界即得固定最高系数有界。结合[弦比较 (2)](../axispair/chord.md#有限图比较)也有
$$
              \int T_x T_y V_p(x,y)\,d\nu
                       \le C\langle H\rangle_q Z u_x u_y .
$$
特别若 $u_i$ 可取实际 $\gamma_i$ 的固定倍，三处费用同时是所需的单位。上面的 $D$ 是真实三荷二点除以二荷二点，(3) 单独没有给出它的上界。
