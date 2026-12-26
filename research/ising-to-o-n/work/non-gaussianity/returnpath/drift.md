# 真实桥当前点的双窗导数和后段缺口

**研究推导，待复核。** 将[单窗的当前点导数](../traceaxis/pole.md)改为两窗。允许一枚探针是待选的真入点，另一枚必须是主桥的终点窗。此处计算的是**物理图**的导数，维数不用限于三、四，也不用条件振幅的正关联。

## 结论

有限零场铁磁球面图，整数 $N\ge2$，正的平方半径 $q_j$，磁腿含实际半径。取两个实轴 $Y,X$，记
$$
   V(g,f)=\langle Y_gY_f\rangle_q,\quad V(i,f)>0,\qquad
   W_i(g)=\frac{V(i,g)V(i,f)}{q_i},
   \qquad D_i(g)=V(g,f)-\mathbb E_{if}^q V_{q-T}(g,f).
$$
$g,f$ 是任意非负窗，$\mathbb E_{if}^q$ 用普通桥 $i\to f$ 以自身质量归一，$T$ 是实际占用。则
$$
 \boxed{\begin{aligned}
     D_i(g)&\ge \frac{2N}{N+2} W_i(g),\\
     q_i|\partial_{q_i}V(g,f)|
            &\le C_N\sqrt{D_i(g) W_i(g)}\le C'_N D_i(g).
 \end{aligned}}                                                     \tag{1}
$$
各项都可沿 $g$ 的任意非负分拆先取绝对值再求和，右端两次用 Cauchy 即可。给定真实前缀后，可用当前活动点和余图重算，主桥的条件终窗仍是 $f$。只用 $D_i(g)\ge0$ 也可见[正交配对的同窗后验 (2)](../traceaxis/exchange.md#全部负腿取真实终点窗)。

## 固定活动点的方向

置 $r=\sqrt{q_i}$，给定 $s_i=r e_Y$。其余点服从删点图加非负纵场 $h_j=rJ_{ij}$ 的律。本节中 $\mathbb E$ 和累积量均在这份律上。对任一窗 $u$ 写
$$
   U_u=c_u+Y_{u\setminus i},\quad c_u=r u_i,\quad
   M_u=X_{u\setminus i},\quad m_u=\mathbb E U_u,\quad
   G_{uv}=\mathbb E M_u M_v-\operatorname{Cov}(U_u,U_v).
$$
下标 $h$ 总指删点图上的场，延拓时取 $h_i=0$。旋转平均给出
$$
    V(i,u)=r m_u/N,\qquad V(g,f)=\mathbb E M_g M_f+
                   (m_g m_f-G_{gf})/N .
$$
对 $u,v\ge0$ 有 $0\le G_{uv}\le m_u m_v$。第一项用[同号两列 (2)](../spur/field.md#一侧荷源)，即 $-G_{uv}=L_{a_u a_v}$，其中 $L(a,b)$ 是删点图在 $z=Y+\mathrm iX$ 两个独立荷源下的对数配分，一律在 $a=b=h/2$ 读。第二项由
$$
 m_u m_v-G_{uv}=\mathbb E(U_u U_v-M_u M_v)\ge0
$$
得到，因为右边是同号两腿在非负纵场下的均值，取实部，用正负荷展开和同号常数即可。

记
$$
      K=\operatorname{cum}(U_f,U_f,U_g),\quad
      C=\operatorname{cum}(M_f,M_f,U_g),\quad
      C'=\operatorname{cum}(U_f,M_f,M_g).
$$

由[三阶符号 (2)](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)，
$$
    L_{a_f a_f a_g}=K-C-2C'\ge0,\qquad
    L_{a_f a_f b_g}=K-C+2C'\le0,
               \qquad C'\le0.                                      \tag{2}
$$

欲算缺口，把主桥染 $Y$，探针染 $X$。由[正交配对](../tensor/passive.md#不带标记)和整体旋转，
$$
 \begin{aligned}
 \mathbb E^q_{if} V_{q-T}(g,f)
   &=\frac{\langle Y_iY_f X_g X_f\rangle_q}{V(i,f)}\\
   &=\frac{\mathbb E[U_f^2 U_g+N U_f M_g M_f-U_g M_f^2]}
                    {(N+2)m_f}.
 \end{aligned}
$$
确实记固定方向下的窗向量为 $\mathbf U_u$。先给整体旋转中纵轴的行向量，再对其正交补上的均匀横轴取二阶矩，接着取纵轴四阶矩，分子成为
$$
 \frac{r\,\mathbb E[N U_f(\mathbf U_g\cdot\mathbf U_f)
                               -U_g|\mathbf U_f|^2]}
                 {N(N-1)(N+2)} .
$$
按固定方向下的横轴对称即得所写之式。代入二点并展开三阶累积量，得到
$$
 \boxed{\begin{aligned}
 (N+2)m_f D_i(g)
   ={}&\tfrac2N m_f^2m_g+\tfrac{N-2}{N}m_f G_{fg}
                             +m_g G_{ff}\\
     &-L_{a_f a_f b_g}-(N-2) C'.
 \end{aligned}}                                                     \tag{3}
$$
各项非负，首项即给 (1) 的第一行。

## 混合导数

令 $H=U_h$，记
$$
 A=\operatorname{cum}(U_f,U_g,H),\qquad
 B=\operatorname{cum}(M_f,M_g,H),\qquad
 R_u=\operatorname{Cov}(U_u,H).
$$
如[纵场方向导数 (6)](../traceaxis/pole.md#控制改变纵场方向的导数)，
$$
      |R_u|\le m_u-c_u,\qquad
      \operatorname{cum}(U_u,M_v,M_h)=-G_{uv}.
$$
后式对不同 $u,v$ 也成立。将 $(U_u-c_u)M_v$ 作整体平面转动，生成元取 $X\mapsto Y,\ Y\mapsto-X$，场的导数为 $-M_h$。再减去 $(m_u-c_u)\mathbb E[M_v M_h]=(m_u-c_u)(m_v-c_v)$ 即得。于是
$$
 \begin{aligned}
     L_{a_f a_g a_h}&= A-B+2G_{fg},\\
    -L_{a_f a_g b_h}&=-A+B+2G_{fg},\\
     L_{a_f a_h b_g}&= A+B .
 \end{aligned}                                                       \tag{4}
$$
第一、二行是 $f,g$ 上半正定双线性型的矩阵元。**不要求这两个混合项有逐项符号。** 分别在这两行用 Cauchy 再相加，因二者之和为 $4G_{fg}$，有
$$
                    |A-B|\le 2\sqrt{G_{ff}G_{gg}}\le 2m_f m_g .
$$

第三行换成 $f,h$ 上的半正定型取负，得
$$
    |A+B|^2\le (-L_{a_f a_f b_g})(-L_{a_h a_h b_g})
                        \le 8(N+2)m_f m_g D_i(g).                  \tag{5}
$$
末步第一因子用 (3)。第二因子由[同窗证明 (7) 前的场方向界](../traceaxis/pole.md#控制改变纵场方向的导数)至多 $4(m_g-c_g-R_g)\le8m_g$。

在固定方向的表达中对 $r$ 求导，同时改变 $c_f,c_g,h$。有
$$
  2q_i\partial_{q_i}V(g,f)=
       \frac{m_g(c_f+R_f)+m_f(c_g+R_g)+A+(N-1)B}{N} .
$$
由 $|c_u+R_u|\le m_u$ 及 (4)–(5)，右侧绝对值至多
$C_N(m_g m_f+\sqrt{m_g m_f D_i(g)})$。
再用 $W_i(g)=m_g m_f/N^2$ 和 (3)，证毕。

## 仍需支付的部分

在[未来点的费用](../onset/future.md#先在当前图计费)中取 $g=\delta_y$。第一行可将
$q_i|\partial_{q_i}V(y,f)|/V(i,f)$
放大为
$$
       C_N\sqrt{\frac{V(i,y)}{q_i}\,
                       \frac{D_i(y)}{V(i,f)}} .
$$
这已经包括条件投影表随前缀改变产生的全部物理漂移。但第二个因子有后段平均，尚不知能否只用初图去重迹上的磁核来控制。单用 $D_i(y)\le V(y,f)$ 不给同一份估计。
