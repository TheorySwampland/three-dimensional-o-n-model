# 在重接点再放一条通场腿的半度响应

研究推导，待复核。模型、极限及 $K,B$ 取[直达路与两条通场路](contact.md)的记号。固定 $N\ge3$ 与有序紧区间 $J$。记 $A=|x-y|$、$q(x)=x/|x|^3$，$|x|,|y|,A\asymp R$。除 $x,y$ 已有的各一枚外腿外，在原点再放**一枚**有编号的外腿，限它终止在一枚场腿上，仍保留所有普通边与场的指数权。原来 $x,y$ 两腿仍限互接或各自通场，归一后记为 $K^+,B^+$。$V_0$ 只读六条普通边的副本数之和的一半。把
$$
        c_\beta=3\beta-\frac{N-1}{2},
        \qquad
        D_R=-\frac{\beta}{4\pi\rho}\,A q(x)\cdot q(y).
$$

## 结论

有某个 $\sigma>0$ 使
$$
 \boxed{\begin{aligned}
       \mathbb E_{K^+}V_0&=c_\beta+D_R+O(R^{-3-\sigma}),\\
       \mathbb E_{B^+}V_0&=c_\beta+O(R^{-3-\sigma}),\\
       \mathbb E_K V_0-\mathbb E_B V_0
            &=\rho'\big(\mathbb E_{K^+}V_0-\mathbb E_{B^+}V_0\big)
                                                +O(R^{-3-\sigma}).
 \end{aligned}}                                                      \tag{1}
$$
只留原点一枚通场腿时的普通半度均值恰为 $c_\beta$。特别当 $x=-y=R\mathbf e_1$ 时，**带原点腿的条件占用差为严格正**，首项为 $\beta/(2\pi\rho R^3)$。若原有序分支有有限右端，未加腿的一对条件占用差在某些温度须变成严格负。这里加腿会改变原点的奇偶条件，不能在两份图间固定每个普通边的次数。

## 一个确切的格 Laplace 算子

令 $\zeta=T+\mathrm iY$，另取一轴 $Z\perp T,Y$。对 $v$ 在原点邻域，置
$$
        a_v=\frac{\nu(\zeta_v Z_x Z_y)}{K},\qquad
        b_v=\frac{\nu(\zeta_v\zeta_x\zeta_y)}{B}.
$$
实配对中 $\zeta\cdot\zeta=\zeta\cdot Z=0$，$\zeta\cdot T=1$。故两分子正好是把新腿放在 $v$ 的未归一权。球面分部给
$$
 \boxed{\qquad
       \mathbb E_{K^+}V_0-c_\beta
            =\frac\beta2\frac{\Delta a_0}{a_0},\qquad
       \mathbb E_{B^+}V_0-c_\beta
            =\frac\beta2\frac{\Delta b_0}{b_0},
       \qquad}                                                     \tag{2}
$$
$\Delta a_0=\sum_{j\sim0}(a_j-a_0)$。事实上有限图以 $F=Z_x Z_y$ 或 $\zeta_x\zeta_y$，$G=\beta\sum_{j\sim0}s_j+hT$，有
$$
       \langle(\zeta\cdot G) F\rangle
         =\langle(N-1+s_0\cdot G)\zeta_0 F\rangle .
$$
右侧含普通边的一项读取两倍普通半度。$h$ 项在正场极限消失，因为所用分母在固定位置的定向零场极限严格正，这里用到下文的大 $R$ 估计。取 $F=1$ 时新腿可随处平移，故均值恰为 $c_\beta$。

## 落到两个几何核

在 $|v|<cR$ 上取充分小的固定 $c>0$，一致有
$$
 \begin{aligned}
       a_v&=m-\frac{m}{4\pi\rho}\frac{A}{|x-v||y-v|}
                                              +O(R^{-1-\delta}),\\
       b_v&=m-\frac{m}{4\pi\rho}
                     \left(\frac1{|x-v|}+\frac1{|y-v|}\right)
                                              +O(R^{-1-\delta})
 \end{aligned}                                                       \tag{3}
$$
对某个 $\delta>0$。第一式中反射 $Y$ 留下 $T_v Z_x Z_y$。对 $T_v-m$ 用[原点二次式](contact.md#一个局部窗与两个横向远点)的证明，同一横轴上两个远窗的配对与中心化二次块的内配对相消，余下 Hessian 的 $ZZ$ 元为 $-m$。于是
$$
       \nu((T_v-m)Z_x Z_y)
                    =-\frac{m^3}{16\pi^2\rho^2 |x-v||y-v|}
                          +O(R^{-2-\delta}).
$$
再除以 $K=m^2/(4\pi\rho A)+O(R^{-1-\delta})$ 即得。第二式中
$$
 \nu((\zeta_v-m)\zeta_x\zeta_y)
       =-m\nu(Y_vY_x)-m\nu(Y_vY_y)+O(R^{-1-\delta}).
$$
确实剩余项都含至少两枚中心化纵腿，或一枚中心化纵腿与两枚横腿，或被横轴反射消去。高阶平均后纵腿付一次逆宽、横腿付半次逆宽，再撤平均，参见[三处粗界](../rigidity/harmonic.md#互离点的粗界)。用 $B=m^2+O(R^{-1})$ 即够。

(3) 的余项取二阶格差分后为 $O(R^{-3-\sigma})$。说明换阶。各格轴上的 $k$ 阶差分对未除 $K$ 的分子由[空带转移](../thresholdshell/elbow.md#从波到点)控制在 $C_k R^{-k}$，对 $b$ 的分子同样。故两份余项的 $k$ 阶差分都至多 $C_k R^{1-k}$。在间距 $l=\lfloor R^{1-\delta/4}\rfloor$ 的 $k$ 个节点作次数小于 $k$ 的插值，用以求原点的中心二差。节点值系数为 $O_k(l^{-2})$，用逐步有限差分 Taylor 式替换为同一多项式，误差至多 $C_k l^k R^{1-k}$。取 $k$ 充分大即得。

现在 $|x-v|^{-1},|y-v|^{-1}$ 在该区域调和，各自格 Laplace 为 $O(R^{-5})$，乘积的格 Laplace 在零处为 $2q(x)\cdot q(y)+O(R^{-6})$。代回 (2) 得 (1) 前两行。末行恰用[无原点腿时的占用差 (1)](contact.md#两份带标签的概率)。

## 仍缺的比较

用 $x=-y=R\mathbf e_1$，置
$$
   H_R=\frac{\mathbb E_K V_0-\mathbb E_B V_0}
               {\mathbb E_{K^+} V_0-\mathbb E_{B^+} V_0}.
$$
每个有序紧区间上大 $R$ 时分母严格正，$H_R\to\rho'$。若分支有有限右端 $b$，取内点 $u$，则
$$
   \lim_{v\uparrow b}\lim_{R\to\infty}
         \int_u^v \frac{(H_R)_-}{\rho}\,d\beta=+\infty ,
$$
用[刚度在退序处消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)。故这份留一枚新腿的正差给了一个局部参照。尚未把它的符号传给不留该腿的两种拓扑。
