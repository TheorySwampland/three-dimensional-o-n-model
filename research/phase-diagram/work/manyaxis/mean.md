# 对非负磁窗作均场耦合可消去单列四阶式的一根负方向

**研究推导，待复核。** 用[单列平方公式](column.md)和[球面 Lee–Yang 定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。本页只问**所有有限铁磁图共同**的最优常数，所构造的升图有大度数，不是对一张固定格点图改温。固定 $d\ge2$，$T,Y$ 为两根不同实轴，测试为实对称矩阵。用双线性形式
$$
 \begin{aligned}
    W(A,B)&=E(T^{\mathsf T} A Y)(T^{\mathsf T}B Y),\\
    Q(A,B)&=\operatorname{Cov}(T^{\mathsf T}A T,Y^{\mathsf T} B Y)
          =\frac{\operatorname{Cov}(C_A,C_B)}{d^2}-\frac2d W(A,B),\\
    S_A&=U^{\mathsf T} A U,\qquad C_A=\operatorname{tr}S_A .
 \end{aligned}
$$
第二行由共同旋转及极化。单列读数 $3W-V$ 正是 $W(A,A)-Q(A,A)$。

## 结论

在任一有限图上固定非零实列 $p\ge0$，写 $P=pp^{\mathsf T}$，$\Delta=-Q(P,P)$。则 $\Delta>0$。存在一族有限零场球面铁磁图和原测试空间到各张新图的实线性映射 $A\mapsto \widehat A$，同时对全部 $A,B$ 有
$$
  \boxed{\begin{aligned}
      W_{\rm new}(\widehat A,\widehat B)&\longrightarrow W(A,B),\\
      Q_{\rm new}(\widehat A,\widehat B)&\longrightarrow
                    Q(A,B)+\frac{Q(A,P)Q(P,B)}{\Delta}.
       \end{aligned}}                                              \tag{1}
$$
特别，若所有图上有 $Q(A,A)\le c W(A,A)$，$c\ge0$，则同一常数还须满足
$$
  \boxed{\quad
      c W(A,A)-Q(A,A)
          \ge c\,\frac{W(A,P)^2}{W(P,P)}
                +\frac{Q(A,P)^2}{\Delta}
                 \qquad(A=A^{\mathsf T},\ p\ge0,\ p\ne0).
        \quad}                                                     \tag{2}
$$
确实由 (1) 对 $A-tP$ 有
$$
   c W(A-tP,A-tP)\ \ge\
           Q(A,A)+Q(A,P)^2/\Delta ,
$$
右侧恒定，对左侧取最小即得。这里两个加项需同时保留。特别取 $c=1$，若有一张有限图和一根非负窗不满足 (2)，则存在另一张有限图使 $3W-V<0$。反过来，若全图上 $3W-V\ge0$，那么每张固定图上的形式 $3W-V$ 在非零矩阵上其实都严格正。因为所有非负窗的 $pp^{\mathsf T}$ 线性张成全部实对称矩阵，且[有界图上的下界](wire.md#不依赖图形的下界)保证 $W$ 正定。这一步不提供体积一致余量。

## 单窗的四阶参数

写 $Z=\sum_i p_i s_i$，$k=E Z_1^2$。有
$$
    k>0,\qquad W(P,P)=E Z_1^2 Z_2^2=\tfrac13 E Z_1^4,\qquad
                    \Delta=k^2-W(P,P).
$$
零场下的 $\phi(t)=E e^{t Z_1}$ 为偶的指数型整函数。由上述 Lee–Yang 定理和 Hurwitz，零点仅在虚轴。按相反两根成对取 Hadamard 乘积，
$\phi(t)=\prod_j(1+t^2/a_j^2)$，$a_j>0$，$\sum a_j^{-2}<\infty$。因 $k>0$ 至少有一对根，故
$$
     \log\phi(t)=k t^2/2-\Delta t^4/8+O(t^6),\quad
     \Delta>0,\qquad
     \log\phi(t)< k t^2/2\quad(t\ne0,\ t\in\mathbb R).
                                                                    \tag{3}
$$
这不需要在有号磁窗上假设同样的结论。

## 取许多独立副本再作小的全连接

取 $m$ 份独立原图，标 $a=1,\dots,m$。在作用中加入
$$
       \frac{\beta_m}{2m}\left|\sum_a Z^{(a)}\right|^2,\qquad
                 \beta_m^{-1}=k-\frac{\tau}{\sqrt m}.
$$
$\tau$ 先固定为任意实数，$m$ 足够大。因 $p\ge0$，所有新增耦合非负，单点自环只贡献常数。引入 $d$ 维实高斯辅助场 $h$，条件于它各份独立，按 $e^{h\cdot Z}$ 改权。令 $X=m^{1/4}h$，则其密度正比于
$$
    \exp\left\{m\left[
       \log\phi(m^{-1/4}|X|)-\frac{k}{2\sqrt m}|X|^2\right]
                                     +\frac{\tau}2|X|^2\right\}.
$$
故 $X$ 连同所有固定阶矩趋于密度正比于
$$
                      e^{\tau |X|^2/2-\Delta |X|^4/8}.
                                                                    \tag{4}
$$
确实近零处用 (3) 有四次上盖，远离零的紧集由严格性，足够远处用 $Z$ 有界，给另一区域 $-c\sqrt m |X|^2$ 的上盖，均可吸收固定的二次项。写 $q=|X|^2$，在 (4) 下记 $v_\tau=\operatorname{Var}q$。其径向密度为
$$
      \mathrm{const}\ q^{d/2-1}
            \exp\{-\Delta(q-2\tau/\Delta)^2/8\},\qquad q>0 .
$$
故 $\tau\to+\infty$ 时 $v_\tau\to4/\Delta$，平移后对高斯密度乘多项式上盖即可。

## 用集体测试抵消无迹部分

在新图上选取对应下列矩阵读数的测试，
$$
   S_{\widehat A}
      =m^{-1/2}\sum_a S_A^{(a)}
             -\frac{W(A,P)}{k^2 m^{3/2}}
               \left(\sum_a Z^{(a)}\right)
               \left(\sum_a Z^{(a)}\right)^{\mathsf T}.
                                                                    \tag{5}
$$
确实右侧对应
$m^{-1/2} I_m\otimes A-W(A,P)(\mathbf1\mathbf1^{\mathsf T})\otimes P/(k^2m^{3/2})$。
给定 $h$ 时，一份的二阶展开为
$$
 \begin{aligned}
     E_h Z &= k h+O(|h|^3),\\
     E_h S_A&= E S_A+\tfrac12 Q(A,P)|h|^2 I+
                                      W(A,P) h h^{\mathsf T}+O(|h|^4).
 \end{aligned}
$$
第二式由
$$
   \operatorname{Cov}((S_A)_{ij},Z_u Z_v)
        =Q(A,P)\delta_{ij}\delta_{uv}+
                  W(A,P)(\delta_{iu}\delta_{jv}+\delta_{iv}\delta_{ju})
$$
得到。张量恒等式只用整体旋转及两对指标内的对称性。两种 Taylor 余量在任意实 $h$ 上都可扩大常数成立，因为原图有限，读数有界。

由给定 $h$ 后的独立性，
$m^{-3/4}\sum Z^{(a)}-k X$ 在四阶均值趋零，中心化和的四阶矩为 $O(m^2)$。于是 (5) 中的集体项可按二阶均值换成 $-W(A,P) X X^{\mathsf T}$。第一项扣掉 $\sqrt m\,E S_A$ 后，条件均值正好有反向的这项。故
$$
     S_{\widehat A}-\sqrt m\, E S_A
        =m^{-1/2}\sum_a (S_A^{(a)}-E_h S_A)
                              +\tfrac12 Q(A,P) q I +o_{L^2}(1).
$$
第一项条件中心化，与第二项正交，协方差趋于原图 $S_A$ 的协方差。被扣掉的固定标量阵不改 $W$ 或 $Q$。因此固定 $\tau$ 时 $W$ 不变而 $Q$ 增加
$v_\tau Q(A,P)Q(P,B)/4$。再取 $\tau\to+\infty$，由原测试空间有限维，取共同对角列即证 (1)。

## 最优比值与进一步检验

若记全体有限图的上确界为 $R_d$，由 (1) 得
$$
      R_d\ge \frac{2}{d+2}
       +\frac{d}{d+2}
          \frac{ Q(A,A)+Q(A,P)^2/\Delta}
               { W(A,A)-W(A,P)^2/W(P,P)}
$$
当分母严格正时成立。若某张有限图的最优比值 $r>2/(d+2)$，在实现该值的 $A$ 上 $Q(A,A)>0$。于是总能选一根非负窗使 $Q(A,P)\ne0$，由 (1) 在有限张副本上改进。与[两份图的增长](growth.md)相比，这里不要求该图是给定点数内的极值，但不限制所需的新点数。

第二个可调项是 (5) 的集体系数。若在极限中多留 $u X X^{\mathsf T}$，即把 (5) 分子中的 $W(A,P)$ 换成 $W(A,P)-u$，则
$$
 \begin{aligned}
   \Delta W&=\frac{u^2 E q^2}{d(d+2)},\\
   \Delta(\operatorname{Var} C/d^2)&=
                       (Q(A,P)/2+u/d)^2 v_\tau .
 \end{aligned}
$$
因此检验 $\operatorname{Var} C\le r\,d(d+2)W$ 时，若 $r\,E q^2>v_\tau$，对 $u$ 取最优还可把增加给缺口反面的量写成
$$
      \max_u\left[\Delta(\operatorname{Var} C/d^2)
                             -\frac{r(d+2)}d\Delta W\right]
        =\frac{Q(A,P)^2}{4}
                         \frac{v_\tau\, r E q^2}{r E q^2-v_\tau}.
$$
(1) 只用 $u=0$。还不能在已经升图后把任意一个有号二次测试直接当成新的非负磁窗，因而没有仅靠形式上的反复消元得到全图判据。
