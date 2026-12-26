# 一次局部重叠可以读出两份 Wick 平方之和

**高斯引理，研究推导待复核。** 设 $X,X'$ 是 $\mathbb R^3$ 上独立同律的实中心平稳高斯分布场。协方差有实偶密度 $c\in L^2_{\mathrm{loc}}$。假定
$$
         \epsilon^{-3}\int_{|v|\le\epsilon}c(v)^2\,dv
                                 \longrightarrow\infty .           \tag{1}
$$
用 $\mathcal R$ 表示局部重叠 $O=X X'$ 的光滑紧支涂抹生成的信息。重叠由两场分别光滑化后相乘取二阶极限定义，因协方差局部平方可积而存在。则在任一开集内部，
$$
                  {:X^2:}+{:X'^2:}
                 \quad\text{可由该开集内的 }\mathcal R\text{ 恢复}. \tag{2}
$$
从而 $X_\pm=(X\pm X')/\sqrt2$ 的两份 Wick 平方都可恢复。需要的仅是不同位置的两次重叠读数及确定性中心化。

## 核的选取

取光滑非负实偶函数 $\rho=\psi*\check\psi$，其中 $\psi$ 非负、紧支且非零。令 $\rho_\epsilon(v)=\epsilon^{-3}\rho(v/\epsilon)$，
$$
        M_\epsilon=\int \rho_\epsilon c^2,\qquad
        k_\epsilon(v)=\rho_\epsilon(v)c(v)/M_\epsilon .
$$
$M_\epsilon\to\infty$。$k_\epsilon c$ 为概率密度，$\|k_\epsilon\|_1\lesssim M_\epsilon^{-1/2}$，$\|k_\epsilon\|_2^2\lesssim(\epsilon^3 M_\epsilon)^{-1}$。另有每个固定 $A$ 下
$$
             \sup_u\int_{|w|\le A\epsilon} c(u+w)^2\,dw
                           \lesssim_A \epsilon^3 M_\epsilon .        \tag{3}
$$
事实上 $c^2$ 是 $O$ 的协方差，故 $\rho_\epsilon*c^2$ 的绝对值至多其在零点的值。$\rho$ 在原点附近有正下界，有限覆盖给出 (3)。

## 只保留一次收缩

固定非负或有符号光滑紧支 $f$，先取光滑紧支 $k(v)$，读
$$
          \iint f(x)k(v)\{O(x)O(x+v)-c(v)^2\}\,dx\,dv.              \tag{4}
$$
这由重叠的张量积和确定性积分得到。在实际读数中只对这样的光滑 $k$ 扣除常数。Wick 展开有两个部分。

* 二阶部分为
  $$
   \iint f(x)k(v)c(v)
      \big\{{:X(x)X(x+v):}+{:X'(x)X'(x+v):}\big\}\,dx\,dv .
  $$
* 四阶部分为
  $$
   \iint f(x)k(v){:X(x)X(x+v):}\,{:X'(x)X'(x+v):}\,dx\,dv .
  $$

各式也可先给两个场作光滑化。二阶部分中，先对 $x$ 积分的随机变量在 $v$ 变化时二阶连续，直接由两种配对和 $c$ 在紧集内的平移二阶连续性得到。四阶部分的平方范数至多
$$
   C_f\int_{u\in K} c(u)^2
                 \iint |k(v)k(w)|\, c(u+v-w)^2\,dv\,dw\,du,        \tag{5}
$$
其中 $K$ 为固定紧集，$k$ 的支撑限制在一个固定球内。确实两份独立，故平方时得到两种配对之和的平方。先用平方和的两倍放大；第二种配对可交换第二对的位置，将 $w$ 换成 $-w$，把 $f$ 的两个因子都用支撑和一致上界估计。此时 (5) 中 $k(w)$ 相应换成 $k(-w)$，下文只取偶核。上述光滑化的收敛也由同样的配对式给出，用两种光滑化之间的协方差替换 $c$，各自于紧集内二阶收敛。

固定 $\epsilon$，将偶核 $k_\epsilon$ 在固定倍 $\epsilon$ 的支撑内作光滑 $L^2$ 逼近。二阶部分由 Cauchy 收敛。对四阶部分，(5) 中两核卷积的上界是 $\|k\|_2^2$，故同样收敛。这定义的是整个**中心化读数**的极限，不需要 $\int \rho_\epsilon c^3$ 存在。

最后取 $k=k_\epsilon$。二阶部分因 $k_\epsilon c$ 为向零集中的概率密度，收敛到 (2) 的 $f$ 读数。四阶部分中 (5) 的内二重积分按 (3) 和卷积上界一致有界，在 $c^2$ 的每个有限 Lebesgue 点 $u$ 又至多为
$$
          \frac{C}{\epsilon^3 M_\epsilon}
                      \int_{|z|\le A\epsilon} c(u+z)^2\,dz=o(1).
$$
故 (5) 趋零。支撑的微小扩张始终可留在给定开集内，完成恢复。
