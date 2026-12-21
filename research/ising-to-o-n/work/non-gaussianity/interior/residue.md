# 任意弱外端的二访与一访的尖锐上界

**研究推导，待复核。** 用[弱外端的二次式](polynomial.md)的三维临界自由 XY，磁高斯反设 W、无纯接触子列、普通上纪录及同一共同极限。$h,\lambda$ 是[内盒响应 (1)](response.md)的两个密度。实际时间由任意外端 $w$ 起计。

## 结论

在互异标记位置 $x,y$ 和终点位置 $b$ 上，取极限测度
$$
 \frac1{N\bar h}\sum_t
     \int\sum_{i,j}\frac{T_{i<j}}{(N b_R)^2}
       \delta_{(i/R,j/R,t/R)}\,d\mu^J_{wt}
           \ \longrightarrow\ B_b(x,y)\,dx\,dy\,db .
$$
这里 $i<j$ 指沿步列的顺序。只在分离开集上主张有密度，并在那里有
$$
 \boxed{\begin{aligned}
   \left|B_b(x,y)-\alpha\lambda(x)G(x-y)G(y-b)\right|
                     &\le \tfrac14 h(b) K(x-y),\\
            \tfrac{\alpha}2 h(x)\le\lambda(x)&\le\alpha h(x)
                                  \quad\text{几乎处处}.
 \end{aligned}}                                                      \tag{1}
$$
$K$ 取全格二荷极限。第二行的上界与真正无穷端在[有双向增长的半径](../ratio/infinite.md)上的等号相容。这里不要求外端到达的响应在近区为常数，也不要求其与相同位置全格响应可比。

## 把真空余量留在常数项

沿用[前页 (1)–(6)](polynomial.md#一枚正二荷和多枚负二荷)的记号。对每一组位置，在 $s,t$ 的开右半平面有
$$
                        \Re\frac{s Q_R(st)}{P_R(st)}\ge0 ,
$$
因为分子只比原字期望多一枚 $w$ 上的负磁标签，可以用稳定多项式的一阶对数导数再乘正数。各分离域中分母非零，亦可从有限截断和 Hurwitz 得出。以下取
$$
              a_R^*=q_{1,R}-\ell(g)p_{1,R},\qquad
              d_R^*=q_{0,R}-\ell(g)p_{0,R},\qquad
              C_0=2\sqrt{\sum_j c_j^2/Q_j^2} .
$$
这里 $a_R^*,d_R^*$ 是局部多项式系数差。我们证明在每个固定分离域上，
$$
  \int (a_R^*)_-\,dv\to0,\qquad
  \int\left(\left|d_R^*-a_R^* M/L\right|-a_R^* C_0/L\right)_+\,dv
                                                           \to0 .    \tag{2}
$$

先有 $\int |q_{2,R}-\ell(g)p_{2,R}|\,dv\to0$。事实上[正实轴上界 (5)](polynomial.md#外端的包络)除以 $z_*^2$，用二次式逼近和系数包络，先令 $R\to\infty$ 再令 $z_*\to+\infty$，给出该差的正部积分趋零。弱极限 (6) 给总积分趋零。可用稍大的分离域及内部紧支测试完成这一步，再限制到原紧区。于是负部积分亦趋零。

为将极点论证用于变化的位置，按 $E_R(x)\,dv$ 计误差。权的总量一致有界。$P_R$ 的三系数到[允许区间 (2)](polynomial.md#未带外端的系数与点态控制)的距离在此测度下趋零，因为该页给出固定 $x$ 时对其余位置的一致平均，$E_R$ 只依赖 $x$。将 $Q_R-\ell(g)P_R$ 除以 $E_R$ 后，最高系数误差也在此测度下趋零。低两系数一致有界。故只需检验所有这些误差趋零的位置序列上的聚点。如果 (2) 失败，可在相应超额除以 $E_R$ 后仍离零有距的集合中选择这样的序列。

抽取位置及系数收敛子列。记 $1/E_R\to e\ge0$，$a_R^*/E_R\to a_*$，$d_R^*/E_R\to d_*$。极限分母为
$$
            \alpha\big[(L z_*+M)^2-D_0^2\big],
                     \qquad 0\le D_0\le C_0\le M ,
$$
因为 $p_0^-\le\lim p_{0,R}\le p_0^+$，$K\le4\alpha^2 G^2$。极限比值除去正因子后的实部条件为
$$
        \Re\left[s e\ell(g)
                  +s\frac{a_* s t+d_*}
                    {\alpha((L s t+M)^2-D_0^2)}\right]\ge0 .
$$
先在开右半平面用整函数逼近，再送 $s\to\mathrm i$。第一项纯虚，余项为
$$
                  \frac{a_* t-\mathrm i d_*}
                       {\alpha((Lt-\mathrm i M)^2+D_0^2)} .
$$
取 $t$ 从右接近两个极点 $\mathrm i(M\pm D_0)/L$，两个留数都必须非负。合并时二阶极点须被消去，余下简单极点仍须非负留数。这给出
$a_*\ge0,\ |d_*-a_* M/L|\le a_* D_0/L$，即证 (2)。

## 多枚同号标签

将 (2) 与[前页 (6)](polynomial.md#弱极限的三个系数)合并。$a_R^*\to 2L\lambda(x)$ 按弱测度；$d_R^*$ 与 $4\sum_i B(g;x,y_i)/(\alpha Q_i^2)$ 的弱极限差由 $\ell(g)(p_0^+-p_0^-)$ 双向控制。因此在互异位置上按测度有
$$
 \left|\sum_i
       \left(\frac{B(g;x,y_i)}{\alpha Q_i^2}
                   -\lambda(x)\frac{c_i}{Q_i}\right)\right|
       \le \lambda(x)\sqrt{\sum_i c_i^2/Q_i^2}
                      +\frac{\ell(g)}{4\alpha}\sum_i K(x-y_i)/Q_i^2 .
                                                                    \tag{3}
$$
对 $n=1$ 首先得到 $B(g)$ 在分离区绝对连续。对所有 $n$ 即可用几乎处处的密度读此不等式。$k$ 已经消失，只需任取一个离开位置区的非零正窗。

给 $x$ 及 $g$，把所有 $y_i$ 在同一个与 $x$ 及 $g$ 支撑分离的小球中独立均匀平均。位置共面的例外不需要单独考虑，先在互异的分离小盒上推导 (3)，可数覆盖即可。除以 $n$ 以后第一误差消失。用可数小球及微分定理得
$$
     \left| B(g;x,y)-\alpha\lambda(x)G(x-y)(Gg)(y)\right|
                                    \le \ell(g)K(x-y)/4 .
$$
对 $g$ 的非负测试局部化，$\ell(g)=\int gh$，得到 (1) 第一行。这里的局部化可以只用分离长方体上非负乘积测试，故同时证明了含终点位置的测度绝对连续。没有给出 $\lambda=\alpha h$，也没有把误差项当作一定非负。

## 终点周围的两个不同比例

记 $\nu_R$ 为对终点以 $1/(N\bar h)$ 求和的未归一桥测度。取非负光滑紧支终点权 $f$，在以下时间读数的积分中一直乘 $f(t/R)$。令 $\phi$ 为支于 $1<|z|<2$ 的光滑概率密度。置
$$
   \phi_s(z)=s^{-3}\phi(z/s),\quad
   I_s=\int\phi_s(z)G(z)\,dz,\quad
   V_s=\frac{\sum_x \phi_s((x-t)/R)T_x}{N b_R I_s}.
$$
固定二进 $s\in(0,1)$ 时先送 $R\to\infty$。由[一访极限](response.md)，再令 $s\downarrow0$ 有
$$
           \lim_{s\downarrow0}\lim_R\int f V_s\,d\nu_R
                                         =\int f\lambda .            \tag{4}
$$
确实 $\phi_s G/I_s$ 是正近似恒等核。对每个固定 $d>0$，$s<d/4$ 时两壳及终点两两分离。由 (1) 第一行对两个次序求和，
$$
        \lim_{d\downarrow0}\lim_{s\downarrow0}\lim_R
                  \int f V_s V_d\,d\nu_R=\alpha\int f\lambda .       \tag{5}
$$
具体地，若内点 $y$ 在后，则主项含 $G(y-t/R)$，以 $I_s$ 除后是近似恒等核，剩下外点 $x$ 的 $\alpha\lambda(x)G(x-t/R)$ 以 $\phi_d/I_d$ 平均。若内点在先，则两个 $G$ 对固定 $d$ 有界，$\lambda$ 局部可积，对 $t$ 平均后以 $I_s\to\infty$ 除便消失。两项 $K$ 误差也以同样方式消失。

还需
$$
                         \sup_s\limsup_R\int f V_s^2\,d\nu_R<\infty .
                                                                    \tag{6}
$$
将终点按边长 $sR$ 的胞分开，两倍壳连同终点一起置于固定倍数的同心格胞，按[外端的任意阶相对矩 (2)](../interiorbox/power.md)估计。加厚胞重叠有界，$h_R$ 在固定大盒内积分有界，故只须
$$
            \sup_s\limsup_R b_{sR}/(b_R I_s)<\infty .
$$
这由 $I_s\asymp G(s)$、$\sqrt{K(s)}\le2\alpha G(s)$ 给出。格点半径取整或固定倍数增大只用轴值单调性及固定倍率比较。

对任意大整数 $m$，依次取 $m$ 个很小的 $s$，使 (4)、(5) 的一次矩与任意两壳的交叉矩距其最终极限至多 $1/m$。用这些 $V_s$ 的算术平均，在 $f\,d\nu_R$ 上取均方下界。由 (6) 对角只需 $O(1/m)$，故
$$
               \left(\int f\lambda\right)^2
                   \le\alpha\left(\int f h\right)\left(\int f\lambda\right).
$$
这对所有非负 $f$ 成立，得到 $\lambda\le\alpha h$。另一方向由[一访的同号三角](response.md#改换终点)已经得到。
