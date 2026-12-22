# 任意分量的正交配对二次型及任意阶同窗后验

**研究推导，待复核。** 有限零场铁磁球面图，任意整数 $N\ge2$，半径随点可变。按[当前点导数](pole.md)用两个实际正交分量 $Y,X$，$z=Y+\mathrm i X$，$V(i,j)=\langle Y_iY_j\rangle$，$F=2V$。取非负 $i,f$，允许 $i$ 为窗，$W=V(i,f)>0$ 可任意小。写
$$
                d=V(f,f)^2-\langle Y_f^4\rangle/3 .
$$
读一条普通 $i\to f$ 桥，按质量归一为概率，$\mathbb E_{if}$ 表这份期望。星号读完后按实际剩余半径计算。每个真实停止前缀均可把当前图、活动点代入，再取未读桥的条件平均。关于两窗均可拆分时的**普通**二点比较见[弱腿与两个探针](../spur/mixed.md)。以下补一个带号方向的半正定结论，另将一端保留 $f$ 的形式推广到全部阶数。

## 正交亏损的符号

对任意实窗口定义
$$
  a(ij;kl)=V(i,j)V(k,l)-\langle Y_i Y_j X_k X_l\rangle,\qquad
  S(u,v;i,g)=\tfrac12\{a(iu;gv)+a(iv;gu)\}.
$$
$a$ 在每一对内对称，两对也可交换。则
$$
     \boxed{\quad S(x,x;i,g)=a(ix;gx)\ge0
              \qquad (x\text{ 实},\ i,g\ge0).\quad}                 \tag{1}
$$
为证，在[三阶符号 (2)](pole.md#一个带任意纵向背景的三阶符号)中取正、负两源分别为 $0,tg$，$t\ge0$。该处的三阶导数符号在**独立**非负的两组源上有效，因为齐次多项式的证明未要求两组相等。边界零源由连续性处理。于是 $L_{a_x a_x b_i}(0,tg)\le0$，这里 $L$ 为双荷源的对数配分，导数下标中的 $a,b$ 就是正、负两组源。总荷配平使该导数在 $t=0$ 为零。取一次系数，
$$
    L_{a_x a_x b_i b_g}(0,0)
       =\operatorname{cum}(z_x,z_x,\bar z_i,\bar z_g)
       =-8a(ix;gx).
$$
确实按球面配对，两个同号的腿不能相接，余下两种接法各给四倍指定配对的单实色质量。因此即使 $i,g$ 各为不同单点，$S$ 对第一组仍为半正定。等价地，[弱腿比较](../spur/mixed.md#同号两腿的双线性型)中的 $R_{ig;\cdot,\cdot}$ 对任意 $i,g\ge0$ 是半正定的。这里没有要求其各个非对角元非负。

以 $d_g=a(gg;gg)$ 表单窗亏损。由 (1)，$d_g$ 对非负增量 $v$ 的方向导数 $4S(g,g;g,v)$ 非负，而[同向磁腿交错](tilt.md#与普通源相同的交错)给
$$
         S(g,g;i,g)\le V(i,g)\sqrt{d_g}\qquad(i,g\ge0).
$$
因此对实 $|x|\le f$ 取 $t_\pm=f\pm x/2$，
$$
      S(t_\pm,t_\pm;i,f)
          \le 2S(t_\pm,t_\pm;i,t_\pm)
          \le \tfrac{27}4 W\sqrt d,
       \qquad S(x,x;i,f)\le27 W\sqrt d .
$$
后一式将前两式相加即可。给任意有限非负分拆 $f=\sum_j f_j$，则 $S(f_j,f_k;i,f)$ 是一组向量 $v_j$ 的 Gram 矩阵。由实色配对质量非负，
$$
      \sum_j\|v_j\|\le\sum_j\sqrt{V(i,f_j)V(f,f_j)}
                      \le\sqrt{W V(f,f)},\qquad
      \sup_{|\epsilon_k|\le1}\left\|\sum_k\epsilon_k v_k\right\|
                             \le\sqrt{27W\sqrt d}.
$$
逐行挑选符号即得这张矩阵的逐项绝对值和至多 $\sqrt{27}W\sqrt{V(f,f)}\,d^{1/4}$。这给所引文的其中一项另一种证法。

## 全部负腿取真实终点窗

对任一组非负窗 $\mathbf x=(x_1,\ldots,x_m)$，写
$$
 \begin{aligned}
   P_m(\mathbf x)&=\frac1{m!}
                \left\langle\prod_{j=1}^m z_{x_j}\,\bar z_f^m
                                              \right\rangle,\qquad P_0=1,\\
   \Delta_m(\mathbf x)&=P_m(\mathbf x)-
                                  \mathbb E_{if}P_{m,*}(\mathbf x).
 \end{aligned}
$$
下标 $x^m$ 表 $m$ 个相同窗。对任意 $m\ge1$，
$$
 \boxed{\begin{aligned}
     \Delta_m(\mathbf x)&\ge0,\\
     \Delta_m(x^m)&\le m P_{m-1}(x^{m-1})\Delta_1(x).
 \end{aligned}}                                                     \tag{2}
$$
特别对一枚平面标记位置 $x$，
$$
      0\le U_x(f,f)-\mathbb E_{if}U_{x,*}(f,f)
                 \le4 F_{xf}\{F_{xf}-\mathbb E_{if}F_{xf,*}\}.
                                                                    \tag{3}
$$
这里 $U_x(f,f)=\langle z_x^2\bar z_f^2\rangle$。同时有 $0\le\Delta_1(f)\le2\sqrt d$。因而任意 $m$ 下对**正腿**的全部非负分拆先取绝对误差再求和，若各腿合计均为 $f$，上界为 $2m P_{m-1}(f^{m-1})\sqrt d$。已固定的负腿都要保留 $f$。

为证，令 $Z(a)=\langle e^{z_a+\bar z_f}\rangle$。按总荷配平，正源的 $m$ 次混合导数在零点的值就是 $P_m$。用
$$
       \frac{\partial_{a_i}Z(a)}{F_{if}}
                          =\mathbb E_{if} Z_*(a)                    \tag{4}
$$
其中 $\partial_{a_i}$ 表沿起点权 $i$ 的方向导数。事实上新增的正腿必须配到一根负腿。负腿用相同的 $f$，其选择数正好抵消指数多出的阶乘因子。以[实际链时间](active.md#普通链的绝对时间)读完它才在余图计算剩余的词。固定同一负源，按[单侧荷源](../../phase-diagram/charge.md)的 Rayleigh 比较逐次加其余正腿，新增腿的归一化响应不增，结合 (4) 给 (2) 第一行。零系数可从正点取极限。

同一正方向 $a=t x$ 下，$Z(t x)$ 及 (4) 两侧是归一的整个函数。有限稳定逼近中第一份的根参数 $\lambda_j$ 和第二份的 $\mu_j$ 满足
$$
                  \lambda_j\ge\mu_j\ge\lambda_{j+1}\ge0 .
$$
确实在固定负源下，正源多项式实稳定且系数非负。对 $t x+u i$ 取 $u=0$ 及一次导数，其比在 $t$ 上半平面虚部非正，故为非负常数加非负留数的实极点之和。两份多项式在零点归一后即有上述交错，不足次数补零。若 $e_m$ 表第 $m$ 个初等对称多项式，则
$$
       e_m(\lambda)-e_m(\mu)
          \le e_{m-1}(\lambda)\sum_j(\lambda_j-\mu_j)
$$
由逐坐标增加即得。乘 $m!$ 并过逼近极限，正是 (2) 第二行。(3) 用 $P_2(x,x)=U_x(f,f)/2$。$\Delta_1(f)$ 的上界由[弱外腿的一次系数](tilt.md#同向与反向倾斜)按一般方差恢复单位得到。

## 两个不同正号标签

在 (4) 中将左端除以 $Z(a)$，得 $\partial_{a_i}\log Z(a)/F_{if}$。其在零点的 Hessian 按[三阶符号](pole.md#一个带任意纵向背景的三阶符号)半正定。写 $p(x)=F_{xf}$，于是
$$
    H(x,y)=p(x)\Delta_1(y)+p(y)\Delta_1(x)-\Delta_2(x,y)
                    \quad\text{是半正定双线性型}.
$$
因 $\Delta_2(x,x)\ge0$ 对 $x\ge0$ 成立，Cauchy 给
$$
  \boxed{\quad
   \left(\sqrt{p(x)\Delta_1(y)}-\sqrt{p(y)\Delta_1(x)}\right)^2
     \le\Delta_2(x,y)\le
   \left(\sqrt{p(x)\Delta_1(y)}+\sqrt{p(y)\Delta_1(x)}\right)^2
              \qquad(x,y\ge0).
 \quad}                                                            \tag{5}
$$

(3) 对所有非负空间权 $w_x$ 给出 $\sum_x w_x\Delta_2(x,x)\le4\sqrt d\,\max_x w_x F_{xf}/f_x$，要求分子非零处有 $f_x>0$。若在定标尺度 $R$ 有 $w_x\lesssim1/(R^3 b_R)$，$f_x\gtrsim1/(R^3\sqrt{g_R})$，$F_{xf}\lesssim\sqrt{g_R}$，则费用为 $C(g_R/b_R)\sqrt d$。这点明只用一枚普通亏损时的振幅限制。(2)–(5) 仍然针对末图的条件平均，没有将其改为每张末图上的绝对值，也没有允许负腿另按终点位置分拆。
