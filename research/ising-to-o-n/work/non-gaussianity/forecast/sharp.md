# 在零方向的边界上取横向变分

**研究推导，待复核。** 用[两次横向报告](four.md#四阶型)的取态、W、宽二荷纪录及完整四阶式。取固定有限 $N\ge3$。用两根横色随位置变动，使主色的减量只有小参数的二次，而另一横色承接一次项。本页保留实系数和一次项相消后的负平方。

## 结论

以 $A(fg;hk)$ 表[正交配对亏损](pump.md#结论) $a(fg;hk)$，以便将小写 $a$ 留作空间窗。取严格正连续窗 $a$、非负连续窗 $u$ 和任意有号实连续窗 $h$。记
$$
           \phi=\frac{G h}{G a},\qquad
           b_0=h\phi-\tfrac12 a\phi^2,\qquad
           B_a(f,g)=S(a,a;f,g).
$$
两个相邻字母在 $A$ 的同一对内表示两条不同的腿。窗表达式中乘法则为逐点乘法。则
$$
   \boxed{\qquad
         A(a u;h h)\ \le\
             B_a\big(u,\,2 h\phi-a\phi^2\big).
        \qquad}                                                    \tag{1}
$$
右侧没有截负。$h=a$ 时等号成立。具体地，下式是关于 $h$ 的半正定二次型，$h=a$ 在其零空间，
$$
          B_a(u,h^2/a)-A(a u;h h)
                  -B_a\big(u,\,a(h/a-\phi)^2\big).
$$
若 $a$ 仅为非负非零，(1) 由连续性仍成立，最后一式则仅在商有意义时使用。

还有对所有实连续 $b\ge b_0$ 的同向四阶不等式
$$
   \boxed{\qquad
              d(h)+4 B_a(b,b)-4 A(a b;h h)\ge0 .
       \qquad}                                                     \tag{2}
$$
这里 $b_0$ 及 $b$ 均可带号。两式适用于已经取极限的完整四次项，包括[没有可见根的情形](residue.md#两种情形)。

## 从一个未来方向实现指定的三个分量

记时间方向和两根横色组成的列为 $F=(F_0,F_1,F_2)$。按[同一报告的次序](pump.md#同一报告的次序)，只要存在逐点半正定的连续横色块 $Q$ 使
$$
                 g=(F_0,(I+QG)(F_1,F_2))\in\overline{\mathscr C},
$$
就有
$$
        P(F)\ge0,\qquad \partial_{(u,0,0)}P(F)\ge0,
                    \qquad P(F)=2 C_4(F;F).
$$
后一方向不随横向报告改变。由 $O(N)$ 不变性及[两色恒等式](four.md#四阶型)，写 $x=F_0+F_1,\ y=F_0-F_1,\ z=F_2$，则
$$
      P(F)=S(x,x;y,y)+d(z)-2 A(x y;z z).
                                                                    \tag{3}
$$
确实只含两枚 $z$ 时，同时间色及同第一横色的系数符号相反。合并后为 $-2 A((F_0+F_1)(F_0-F_1);z z)$。

先令 $b>b_0$，有一致余量。取 $s>0$ 小，准备令
$$
 \begin{aligned}
   F&=(a,a-s^2 b,s h),\\
   g&=(a,a-s^2 t,s k),\qquad
          k=a\phi,\qquad t=\tfrac12 a\phi^2+\delta ,
 \end{aligned}
$$
其中 $\delta>0$ 小于 $b-b_0$ 的一致余量。于是 $g$ 严格未来，因其 Lorentz 平方为 $2a s^2\delta-s^4 t^2$。把横向两列分别记作 $F',g'$，置 $D=g'-F'$。逐点有
$$
     D^\top(G F')=s^2 (G a)(b-b_0-\delta)
                                      -s^4 (b-t)G b>0 .
$$
所以 $Q=D D^\top/(D^\top G F')$ 正是所需的横色块。此处 $D^\top G F'$ 指每个位置的内积，不在空间求和。取固定的 $s,\delta,b$ 作这份报告，再逐次取限，无须对趋向奇异的报告矩阵有统一传递速度。

在 (3) 中 $x=2a-s^2 b,\ y=s^2 b,\ z=s h$。因此
$$
 \begin{aligned}
     P(F)/s^4 &\longrightarrow d(h)+4 B_a(b,b)-4 A(a b;h h),\\
     \partial_{(u,0,0)}P(F)/(4s^2)
              &\longrightarrow 2 B_a(u,b)-A(a u;h h).
 \end{aligned}
$$
由两式的符号得到 (2) 及 $A(a u;h h)\le2 B_a(u,b)$。令 $b\downarrow b_0$ 得 (1) 和 (2) 的边界情形。

## 直接推论

令 $h$ 为非负非零窗，仍记 $\phi=Gh/Ga$，$M=S(a,a;h,h)$，$L_1=S(a,a;a,h)$，$L_3=S(a,h;h,h)$。取 $u=h$，左侧恰为 $L_3$。故
$$
     L_3+ B_a(h,a\phi^2)
              \le 2B_a(h,h\phi)
              \le 2\big(\sup_{\operatorname{supp} h}\phi\big)M.    \tag{4}
$$
特别[两次报告 (1)](four.md#结论)中的 $L_3$ 上界可取系数二，且左侧额外保留一项至少为 $(\inf_{\operatorname{supp}a}\phi)^2 L_1$ 的非负量。也可将两窗交换。

$N=3,4$ 时另由[振幅负关联](../frame/product.md#先换配对方向再作两次-cauchy)，$A(a u;h h)\ge0$ 对非负实窗成立。记正测度 $\mu_{a,u}$ 为 $B_a(u,\cdot)$。于是有
$$
       \int a\left(\frac{G h}{G a}\right)^2d\mu_{a,u}
                    \le 2\int h\frac{Gh}{Ga}\,d\mu_{a,u}
                       \qquad (h\ge0).                            \tag{5}
$$
这是对一般非负测试 $u$ 的结论。对所有 $N$ 的带号 $h$ 则应保留 (1) 的左侧；这里没有将 $A(a u;\cdot,\cdot)$ 断言为半正定。
