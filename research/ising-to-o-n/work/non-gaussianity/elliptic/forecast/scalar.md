# 只读一个横色也能控制温度导数

**研究推导，待复核。** 本页补上[径向导数](temperature.md)的 $N=3$ 情形，并允许在任意 $N\ge3$ 只读一个横色。用固定有限连通图、度数和边强有界、$f>0$。真实坐标都带 $\sqrt2$。记
$$
       h_i=\sum_j K_{ij}\sigma_j,\qquad
         D_i=\operatorname{Cov}(M^2,\sigma_i\cdot h_i)
                                          +2 f_i G(i,f).
$$
读一根横色 $Y$，用[单变量三角方程](triangle.md)的 $c,r,I,Q$。取一个独立集 $A$，在它的全部邻点已读之后再读 $A$ 中各点，次序预定。记 $\mathcal H_i$ 为即将读 $i$ 的资料。置
$$
  \mathcal W_i^+=1+
        \sum_{j\in\{i\}\cup\{j:K_{ij}>0\}}
           \mathbb E\!\left[
              \frac{\mathbb E[r_j\mid\mathcal H_i]^2}
                              {\mathbb E[I_j\mid\mathcal H_i]}
                        \right].
$$
对于邻点 $j$ 也使用**读 $i$ 以前**的资料。$\mathcal W_i^+$ 只跟有限图、磁窗和次序有关，不涉及三角方程的解。按有界个独立集分开，就可为每点各取一项。也可在某一局部集合内操作，令它以外的大部分横色保持未读。

## 结论

对每个 $d\ge1$，
$$
    \boxed{\qquad
       \sum_i\frac{(|D_i|-\epsilon_d V_0)_+^2}{\mathcal W_i^+}
                   \le C(1+d)^3\delta,\qquad
                       \epsilon_d=C^{d+1}/d! .
             \qquad}                                                \tag{1}
$$
求和可只取要检验的点。常数不依赖体积、窗下界或 $d$。这里使用了空间能量中的每条原边，以及本点的横色导数。高维时[垂直投影](temperature.md)可去掉分母中的邻点，并改善 $(1+d)^3$，但必须多读横色。

## 一个随邻场改变的试验函数

写 $y=Y_i$，$h=h_i^Y$，$q(y)=1-y^2/2$，$\nu(dy)=c_N q(y)^{(N-3)/2}dy$。给定任意光滑偶函数 $t_0(y)$，定义
$$
 \begin{aligned}
    (\mathcal A b)(y)&=y\int_0^y b(v)\,dv,\qquad
         F(y,h)=\left(e^{h^2\mathcal A/2}t_0\right)(y),\\
     T(y,h)&=e^{-hy}F(y,h),\qquad
     H(y,h)=-T(y,h)+h e^{-hy}\int_0^y F(v,h)\,dv .
 \end{aligned}
$$
在所用有界 $h$ 区间，$T,H$ 的 $L^2(\nu)$ 范数至多 $C\|t_0\|_2$。确实从零到 $y$ 的积分算子在此空间有界，按 $q(y)\le q(v)$ 和 Cauchy 即可，故指数级数收敛。光滑性也可在每个有限阶光滑范数下用同一构造。两条关键等式为
$$
               T_h=yH,\qquad T_y+H_y+hH=0 .                        \tag{2}
$$
第一式用 $F_h=h\mathcal A F$，第二式直接微分。

在点 $i$ 的球面先验上，取全向量场 $\eta$，$h=\eta^Y$。则
$$
              \int T(y,h)e^{\eta\cdot\sigma}\,d\mu(\sigma)
                       \quad\text{只依赖 }|\eta| .                 \tag{3}
$$
为证，取 $x$ 为任一垂直 $Y$ 轴的实坐标。对旋转 $y\mapsto x,\ x\mapsto-y$ 的生成元分部积分，
$$
          \int (\eta^x y-hx)U(y,h)e^{\eta\cdot\sigma}
                    =\int x U_y(y,h)e^{\eta\cdot\sigma}
$$
对 $U=T,H$ 都成立，$h$ 当参数。用 $\eta^x\partial_h-h\partial_{\eta^x}$ 作用于 (3)，得到的被积式在积分后即 $x(T_y+H_y+hH)e^{\eta\cdot\sigma}$，故为零。这个构造把一份仅依赖 $y$ 的初值延拓为对任意真实邻场都给径向答案的函数。

## 由原边增量支付邻场导数

证明
$$
       \sum_i \frac{|\operatorname{Cov}(M^2,T(Y_i,h_i^Y))|^2}
                                {\mathcal W_i^+}
                                \le C\|t_0\|_2^2\,\delta .          \tag{4}
$$
对每个独立集使用相应的三角方程。由[散度式 (2)](triangle.md#结论)和 (2)，
$$
 \begin{aligned}
  \operatorname{Cov}(M^2,T(Y_i,h_i^Y))
   &=\mathbb E\left[r_i c_i T_y+\sum_j K_{ij}r_j c_j yH\right]\\
   &=\mathbb E\left[r_i H\,\partial_i c_i-f_i y H c_i+
               \sum_j K_{ij}r_j(c_j-c_i)yH\right].
 \end{aligned}                                                       \tag{5}
$$
第二式用 $p^{-1}\partial_i(p r_i)=h r_i-y(f_i+\sum_j K_{ij} r_j)$，由[空间旋转 (4)](../space.md#两个独立的旋转参数)对单个系数即可。把 $y c_iH(f_i+\sum K_{ij}r_j)$ 中含 $\partial_i(p r_i)$ 的项分部到 $c_i H$，其余 $T_y+H_y+hH$ 恰好消掉。

固定 $\mathcal H_i$，邻点 $\{c_j\}$ 与 $h$ 都已确定，$c_i$ 只依赖本次 $y$。用 $\bar r_j,\bar I_j$ 记此条件下的均值，$\mathbb E_*$ 表同一条件期望。作为 $y$ 的未归一密度，$r_i,I_i$ 分别与 $\bar r_i q\,d\nu,\bar I_i q^2\,d\nu$ 可比，由[单点两个幂次](before.md#单点权的两个幂次)。另有对每个邻点
$$
 \begin{aligned}
    \mathbb E_*[r_j\,;\,Y_i\in dy]&\lesssim \bar r_j\,d\nu(y),\\
    \mathbb E_*[Q_{ij}\,;\,Y_i\in dy]&\gtrsim K_{ij}\bar I_j\,d\nu(y)
                                      &&(|y|\le1),\\
                    \bar I_i&\gtrsim K_{ij}^2 \bar I_j .
 \end{aligned}                                                       \tag{6}
$$
核对时先固定其它所有横色。$r_j$ 或 $I_j$ 的未归一密度去掉 $e^{hy}\nu(dy)$ 后是 $q$ 的非负幂级数。在 $1/2\le q\le1$ 时它不小于 $q=1$ 值的固定倍数。确实把碰到 $i$ 的每条边的每种颜色的次数先按奇偶约到零或一。加回两根同色同边副本时，绝对坐标有界，故积分比至多为常数乘该边幂级数的阶乘比，所有加回费用一致有界。约完的 $i$ 处次数和有界，得到所称比较。在全区间内只需用 $q=1$ 上界。对 $|y|\le1$，将 $I_j$ 中的 $X_j$ 移到 $i$，得 $Q_{ij}\gtrsim K_{ij} I_j$，再把 $Z_j$ 也移过来得 $I_i\gtrsim K_{ij}^2 I_j$。每次用[移动实际腿](../binary.md#只读一个线性位)的符号和振幅计算，目的点的 $q$ 有正下界即可。将附加条件积回就得 (6)。

对任一函数 $b$ 有
$$
   \int b^2 d\nu\lesssim
               \int_{|y|\le1}b^2d\nu+\int q^2|b'|^2d\nu .
$$
证法是对 $y q^{(N-1)/2}$ 的导数与 $b^2$ 分部积分，在两端用 Cauchy 吸收，内区取固定正下界。更具体地，可在 $|y|\ge1$ 对原函数乘一份在 $|y|\le1/2$ 为零的截断，再在足够靠近端点、导数严格为负的区间使用吸收。剩余紧内区由通常的一维积分和 $|y|\le1$ 的项控制。代入 $b=c_i-c_j$，用 (6) 得
$$
        K_{ij}^2\bar I_j\int|c_i-c_j|^2d\nu
         \lesssim\mathbb E_*[K_{ij}Q_{ij}(c_i-c_j)^2
                                             +I_i(\partial_i c_i)^2].
$$
同理，因 $\bar I_i\gtrsim f_i^2$、$\bar r_i\gtrsim f_i$，有
$f_i^2\int c_i^2d\nu\lesssim\mathbb E_*[f_i r_i c_i^2+I_i(\partial_i c_i)^2]$。
将 (5) 分三项作 Cauchy，先用 $\|H(\cdot,h)\|_2\lesssim\|t_0\|_2$，再对过去取期望，故其平方至多
$$
     C\|t_0\|_2^2\,\mathcal W_i^+\,
          \mathbb E\left[f_i r_i c_i^2+I_i(\partial_i c_i)^2
                      +\sum_j K_{ij}Q_{ij}(c_i-c_j)^2\right].
$$
按每个独立集求和用[三角平方和 (1)](triangle.md#结论)，得 (4)。

## 匹配径向导数

在[一维多项式](temperature.md#由一维多项式读出温度导数)中取球面内一维投影，$\lambda=1/2,\ \beta_0=(N-1)/2$。以对应 (5) 的 $\psi_d$ 取 $t_0(y)=\psi_d(y^2/2)$。由[范数计算](temperature.md#多项式范数)，$\|t_0\|_2^2\lesssim(1+d)^3$。在 $h=0$，(3) 正是用 $t_0$ 的球面积分。将 $\eta$ 的方向取在 $Y$ 的正交补，故它至总次数 $2d$ 的全部系数等于把无插入的积分乘上径向次数因子。由于 (3) 的径向性，这在整个向量空间中成立。

给定其它点，令 $B(\eta)$ 为 (3)。$T$ 不依赖 $X_i$ 或 $\eta^X$，因此插入 $M^2$ 的单点积分由
$(M-f_iX_i+f_i\partial_{\eta^X})^2 B(\eta)$ 给出，括号里的 $M-f_iX_i$ 指不含当前点的常数。径向次数因子除给出 $\sigma_i\cdot h_i$ 外，微分还给 $2 f_i M X_i$。尾项只用沿 $Y$ 正交补的 $B$ 径向级数及其前两次导数，按[同一个阶乘余项](temperature.md#由一维多项式读出温度导数)至多 $C^{d+1}V_0/d!$。减去配分项后，(4) 即给 (1)。
