# 单槽空缺与两荷源的联合齐次化

研究推导，待复核。有限球面铁磁图，$N\ge2$。用[二次因子](vacancy.md)及[同址多标签](exclusion.md)的 $p_b,q_b$ 表示两荷均值，改用 $I_b$ 指第 $b$ 槽选常数的指标，$\bar q_b=\mathbb E I_b$。取辅助高斯协方差为非负列的外积和。以下变换在[两荷反演](../../../ising-to-o-n/work/infrared/sharpness/root-prefix.md#齐次反演)中加入可动的辅助轴。由此可在同一 Hessian 中比较空槽和荷源。

## 每点的锥

先在每点只留有限多个槽。记 $\zeta_i=Y_i^1+\mathrm iY_i^2$，$Y_i'$ 包含其余坐标和添上的一根零坐标，$e$ 为末轴。允许每槽独立改动余坐标的均值，写
$$
        Q_b=(p_b+\zeta_i)(q_b+\bar\zeta_i)
                +(Y_i'+\sqrt{v_b}e+w_b)^2,\quad
               \mathcal F=\mathbb E\prod_b Q_b/v_b .
$$
这是双线性平方。置
$$
       q_b=1/r_b,\qquad w_b=k_b/r_b,\qquad
       p_b=a_b-k_b^2/r_b,\qquad P=\mathcal F\prod_b r_b .
$$
则 $P$ 是槽总数次的实齐次多项式，在下列开管中无零，
$$
          \boxed{\quad
              \Im a_b>0,\quad \Im r_b>0,\quad
                   \Im a_b\,\Im r_b>|\Im k_b|^2
                              \quad(\text{所有 }b).
                 \quad}                                             \tag{1}
$$
事实上
$$
 \begin{split}
 r_b Q_b={}&a_b+\zeta_i+2k_b\cdot(Y_i'+\sqrt{v_b}e)
   +r_b\big(|\zeta_i|^2+|Y_i'+\sqrt{v_b}e|^2\big)
                +\bar\zeta_i(a_b r_b-k_b^2).
 \end{split}
$$
零次与二次项在高斯积分中只能取相同个数，这是前两轴共同转动的结果。实系数由第二轴反射得到。原来的[带辅助轴的锥管](vacancy.md#多一根辅助轴)包含
$\Im p_b>0,\ \Im q_b<0,\ -\Im p_b\Im q_b>|\Im w_b|^2$。直接代入得
$$
          -\Im p_b\Im q_b-|\Im w_b|^2
             =(\Im a_b\,\Im r_b-|\Im k_b|^2)/|r_b|^2 .
$$
因此 (1) 成立。特别 $P$ 在该实开锥中为正，沿开锥内任何方向双曲。$\log P$ 在开锥中凹，且在其双曲锥的简单边界点 $P''$ 限制到切平面后非正。前者可把任意实方向与开锥内的基点限制到二元齐次式，用全实线性因子相乘。后者由双曲锥凸性及简单根隐函数定理即得。

## 实场下的空槽波动

取 $a_b=y>0,\ r_b=1,\ k_b=0$。两荷反向伸缩后是齐次实场，$l_b$ 表示[单槽磁化](vacancy.md#从独立的二次因子开始)。令 $Z_b$ 为只沿辅助轴改变 $k_b$ 的偏导。直接读出
$$
 \frac{Z_b P}P=\frac{2\bar q_b}{\sqrt{v_b}},\quad
 \frac{Z_b^2 P}P=-2(l_b-\bar q_b/v_b),\quad
 \frac{Z_b Z_c P}P=\frac{4\mathbb E[I_b I_c]}{\sqrt{v_bv_c}}\quad(b\ne c).
$$
对第二项用 $\partial_{a_b} (r_b Q_b)=1+\bar\zeta_i$，$Z_b^2 (r_b Q_b)=-2\bar\zeta_i$。故
$$
      \boxed{\quad
          \operatorname{Var}\left(\sum_b f_b I_b\right)
             \le\frac12\sum_b(v_b l_b+\bar q_b) f_b^2 .
          \quad}                                                    \tag{2}
$$
这里先取实有限支撑 $f$。还可保留与任意正荷微扰 $a\mapsto a+t g$ 的交项。写 $A_g=\sum g_b\partial_{a_b}$，则
$$
 \left| A_g \sum_b f_b\bar q_b\right|^2
 \le (-A_g^2\log P)
       \left[\frac12\sum_b(v_b l_b+\bar q_b)f_b^2
                     -\operatorname{Var}\left(\sum_b f_b I_b\right)\right].
                                                                    \tag{3}
$$
这是对数 Hessian 的 Cauchy。齐次的 $A_g=\partial_y$ 允许全图每槽取一。有限槽读数及有此齐次导数的读数经[完整乘积极限](vacancy.md#温度与极限)仍成立。没有把 (2) 右边按无权全槽求和，因 $\bar q_b$ 对同址高阶趋于一。

## 首根处的切向量

在第一根令 $a_b=-s,\ r_b=1,\ k_b=0$，用 $F'$ 表示齐次场变量 $y$ 上的导数。在有有限截断的简单首根上，这是上述双曲锥的边界点。的确沿 $a=y\mathbf1$ 从 $y>0$ 行至第一根之前都在 $P>0$ 的同一连通分量内。写 $A_b=\partial_{a_b}$，$R_b=\partial_{r_b}$。用[首根差商](exclusion.md#同一点的两次差商)的 $\mu_b,c_b,D_{bc}$，再记
$$
      L_{b;c}=\frac{\partial_{p_c}\mathcal F_{-b}}{F'},
                \qquad b\ne c ,
$$
$-b$ 只删掉 $Q_b/v_b$，位置仍为原根。则
$$
       \frac{(A_b P,R_b P,Z_b P)}{F'}
                    =(\mu_b,s\mu_b,2c_b/\sqrt{v_b}) .
$$
在切向量中用半内积 $\langle v,w\rangle_*=-P''[v,w]/F'$。对 $\mu_b>0$，有
$$
 \begin{aligned}
    W_b&= Z_b-\frac{2c_b}{\sqrt{v_b}\mu_b} A_b,\qquad
       V_b=R_b-s A_b ,\\
    \|W_b\|_*^2&=2(\mu_b-c_b/v_b),\qquad
    \|V_b\|_*^2=s\|W_b\|_*^2,\qquad
    \langle W_b,V_b\rangle_*=\frac{c_b}{\sqrt{v_b}\mu_b}\|W_b\|_*^2 .
 \end{aligned}                                                       \tag{4}
$$
这里只用同一槽的二阶部分 $\bar\zeta_i(a_b r_b-k_b^2)$。因而原[逐根矩阵](vacancy.md#多一根辅助轴)在首根处还可与所有其它槽的切向量一起使用。特别，$A_c-(\mu_c/\mu_b)A_b$ 的平方范数恰为 $2\mu_c D_{bc}/\mu_b$，与 $W_b$ 作 Cauchy 得
$$
 \boxed{\quad
     |L_{b;c}-(c_b/\mu_b) D_{bc}|^2
            \le (v_b-c_b/\mu_b)\mu_c D_{bc}.
        \quad}                                                       \tag{5}
$$
这也适用于许多不同位置 $c$ 的实线性组合，右侧的 $2\mu_c D_{bc}/\mu_b$ 换成组合后的实际平方范数。完整乘积的首根简单，故截断后对充分大的截断数也简单。导数收敛即给 (4)–(5)，若只逐点合并其它位置，则[本点方差为零](jump.md#任意本点方差)也可取极限。

同址时 $L_{b;c}=v_b(\mu_b-\mu_c)/(v_c-v_b)$，由 $1/Q_b-1/Q_c$ 直接得到。异址时 (5) 保留了真实删槽引起的偏差，没有断言 $L_{b;c}$ 的符号。
