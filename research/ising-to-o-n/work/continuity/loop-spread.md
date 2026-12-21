# 三分量中单圈的四阶界与宏观通量分散

沿用[三分量圈图](third-loop.md)的记号。第一节只要求任意有限零场铁磁图。随后取三维最近邻模型，固定 $\beta>0,\ m_\beta=0$。不预设该温度的 $\rho_*$ 等于零。以下为研究证明，待复核。

## 一　有限图比较

给定实边表 $a$，写
$$
  S=\sum_{\ell\in\mathcal L} w_\ell^2,\qquad
  U=\sum_{\ell\in\mathcal L} w_\ell^4 .
$$
给每个圈独立均匀选三种颜色之一并取独立公平取向，记 $I_b$ 为第 $b$ 色的有向积分。$I=I_1+I_2$ 的矩母函数就是一个真实旋转平面偏移的配分比，即 $\log\mathbb E e^{tI}=F_{2/3}(ta)$。令 $k=\mathbb E I^4-3(\mathbb E I^2)^2$。则
$$
 \boxed{\quad
    k\ge0,\qquad
    \mathbb E U\le \tfrac32 k+3\sqrt{k\mathbb E S^2},\qquad
               \operatorname{Var} S=\tfrac34 k+\tfrac12\mathbb E U .
      \quad}                                                        \tag{1}
$$

给定圈表逐个平均颜色和取向。每个圈给 $I$ 的系数以概率 $2/3$ 非零，给 $I_3$ 的以概率 $1/3$ 非零，二者不同时非零。故
$$
 \begin{aligned}
  k&=\tfrac43\operatorname{Var} S-\tfrac23\mathbb E U,\\
  \mathbb E I_3^4&=\tfrac13\mathbb E S^2,\qquad
  C:=\operatorname{Cov}(I^2,I_3^2)
              =\tfrac29(\operatorname{Var} S-\mathbb E U).
 \end{aligned}                                                       \tag{2}
$$
另一方面，按[振幅分色 (3)](third-loop.md#二单色-ising-项)，给定第三轴绝对值 $r$ 后，$I$ 和 $I_3$ 独立。前者是给定边权的圆周整数流，由[共同无向图 (2)](cumulant.md#四阶张量)知其条件四阶累积量非负。条件均值为零，故 $k\ge3\operatorname{Var}(\mathbb E[I^2\mid r])$。于是
$$
             |C|\le\sqrt{k\mathbb E I_3^4/3}
                         =\tfrac13\sqrt{k\mathbb E S^2}.
$$
消去 (2) 中的方差，$\mathbb E U=\tfrac32 k-9C$，得 (1)。另有 $\mathbb E S^2\le(9/4)\mathbb E I^4$，直接按圈表条件化用 Jensen。这里第三色本身没有使用四阶累积量的符号。

## 二　真实平面的体积平方根尺度

取实光滑紧支空间向量表 $f$，在格边中点采样
$$
       a_{x,i}= R^{-3/2} f_i((x+\mathbf e_i/2)/R).
$$
各极限均先在固定 $R$ 取偶周期图热力学极限，再送 $R\to\infty$。单独未取向的圈图读数在内层可取上极限。记 $\mathsf P_T$ 为空间无散场的 $L^2$ 正交投影。则
$$
   I\ \Longrightarrow\ \mathcal N(0,\sigma_f^2),\qquad
           \sigma_f^2=\rho_*\|\mathsf P_T f\|_2^2                   \tag{3}
$$
且任意固定阶矩收敛。这里使用的是**整数流**。以下给出从实角流转换的细节。

令 $j$ 为该平面实角流，$c=\beta\nu(X_0 X_{\mathbf e_1}+Y_0Y_{\mathbf e_1})$，$\nu$ 是唯一平移不变态。按[零场曲率谱](pressure-reverse.md#一零磁化时的格点输入)，
$$
       J_R(f)=\sum a_{x,i} j_i(x)
$$
的极限协方差为 $c\,\mathrm{Id}-\rho_*\mathsf P_T$。它还按全部矩趋于高斯。这里说明[高阶流插入消去](ordered-current.md#联合矩)在零磁化时的用法。只读同一平面的流槽，条件于平面外坐标后仍有该文的任意边权次高斯界。极限中对梯度流槽的分部积分变分为 $c(\nabla g,v)$，因边接触项的空间平均在遍历态趋于常数。故阶数至少三的累积量对流槽无散。旋度槽在有间隙的反射内积中范数为零，由上述协方差直接给出。按[旋度的接触项](../lee/ward.md#消去所有高阶流插入)，反射平移、最大相关与 $L^2$ 测试矩界消掉单对角和高重合，故每个这样的累积量都为零。这部分不含磁槽，不用磁化为正或剩余刚度为零。

对 $I$ 的特征函数作实角变分。固定实数 $t$，它等于原自旋律上
$$
    \mathbb E\exp\left\{\pm tJ_R(f)
       -\tfrac12 t^2\sum_{x,i}a_{x,i}^2\,
               \beta(X_x X_{x+\mathbf e_i}+Y_x Y_{x+\mathbf e_i})
       +O_{t,f}(R^{-3/2})\right\} .
$$
误差由 $\sum |a_{x,i}|^3$ 控制。接触和由遍历性趋于 $c\|f\|_2^2$，故上式趋于 $\exp(-t^2\sigma_f^2/2)$。这也给矩收敛。确切地，沿纯虚角逐边取模得
$\mathbb E e^{tI}\le\exp(\beta\sum_e(\cosh(t a_e)-1))$，对固定 $t$ 一致有界。固定 $R$ 时有限支撑上的变分可直接按局部自旋律取极限。

## 三　单圈与分色

由 (1)、(3)，
$$
 \boxed{\qquad
       \mathbb E\sum_\ell w_\ell^4\to0,\qquad
       \sum_\ell w_\ell^2\longrightarrow\tfrac32\sigma_f^2
                                    \quad\text{于 }L^2 .
       \qquad}                                                       \tag{4}
$$
因此最大单圈的 $|w_\ell|$ 在四次均值趋于零。若 $\sigma_f^2>0$，则至少经过一条有非零读数边且代数和非零的圈数依概率趋于无穷。这由 Cauchy 直接得到。更强地，若 $\rho_*>0$，固定任意两个有正间距的非空开球 $B_1,B_2\subset\mathbb R^3$，则
$$
  \boxed{\qquad
   \#\{\ell:\ell\text{ 同时到达 }RB_1\text{ 和 }RB_2\}
                    \longrightarrow\infty \quad\text{依概率} .
  \qquad}                                                           \tag{5}
$$
确实，选两个球内的紧支光滑向量窗 $f,g$ 使 $(f,\mathsf P_T g)\ne0$。在离对角处该投影核是牛顿核的二阶导，在两球心连线方向取分量并缩小支撑即可。由 (4) 极化，
$\sum_\ell w_\ell(f)w_\ell(g)$ 在二次均值趋于非零常数，而
$$
   \sum_\ell w_\ell(f)^2 w_\ell(g)^2\le\sqrt{U(f)U(g)}
$$
在一次均值趋零。Cauchy 迫使乘积非零的圈数依概率趋于无穷。每条这样的圈都必须访问两个球。这里内层概率的极限可用下极限，不需要在无限格给单圈选取编号。

所以只需在某一对这样的球、某个固定整数 $K$ 及无穷尺度列上有至少固定正概率至多 $K$ 条圈同时到达，即足以证明三分量零刚度。这个几何条件尚未证明。

给定未分色的圈，任取 $t=(t_1,t_2,t_3)$，三个有向读数的联合条件特征函数是
$$
            \prod_{\ell}\frac13\sum_{b=1}^3\cos(t_b w_\ell).
$$
在 $\max_\ell |w_\ell|$ 充分小时，对数等于 $-|t|^2 S/6+O_t(U)$。故条件特征函数依概率趋于 $\exp(-|t|^2\sigma_f^2/4)$。允许各色用不同测试，平方项变成三个 $S$ 之和的相应加权，四阶余项用三个 $U$ 的和控制。因而三个颜色的有向流有独立的高斯极限，各为 (3) 协方差的一半。取矩时可用
$$
  1+\tfrac13(\cosh x-1)\le 1+\tfrac23(\cosh x-1)
$$
及 Hölder，得到联合指数矩控制。所得单色读数恰是给定第三轴振幅后在单色 Ising 配对圈上取向的读数。

(4) 是宏观紧支测试下的分散。它并未让[块号试验 (4)](third-loop.md#三两个极限的次序)中的增压和二阶导数交换极限。两边涉及的测试支撑和参数区间不同。
