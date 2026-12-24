# 两张磁端输运表的确定极限

**研究推导，待复核。** 在[角电荷的正输运](coupling.md)中，磁端数 $m$ 送到无穷后整张表按测试函数集中。另一张由条件端点协方差确定的对称正表有同一极限。前者的不对称部分也就消失。证明用实根控制一次扰动，再由一份正测度的 Laplace 变换消掉一项可能的方差。

## 结论

沿用[固定磁端数](coupling.md#固定磁端数的矩)的 $C_n,u_i,v_i,U_h,V_h,A(h,k),\mathbb E_m$ 及[高斯反设](coupling.md#高斯反设的后果)。即在三维最近邻、固定有限 $N\ge3$、周期磁化率端点、W、可积二荷纪录上，用光滑非负磁窗 $f$，$G(f,f)=1$，$a_h=G(fh,f)$，$G_{hk}=G(fh,fk)$。下文 $h,k$ 是在 $f$ 支撑上取值的实光滑测试。另定义
$$
        D_{ij}=\frac1m\left(u_i u_j-
                       b_i b_j\frac{C_{n-e_i-e_j}}{C_n}\right),
              \qquad D(h,k)=\sum_{i,j}h_i k_j D_{ij} .
$$
这里只在 $m\ge1$ 使用 $D$。它是 $-\log C_n$ 关于 $b$ 的 Hessian，在两端各乘一个 $b_i$ 再除以 $m$。因此 $D$ 半正定，逐项非负，行和为 $u_i/m$，总质量一。逐项非负见[实稳定性](coupling.md#固定一张表)，半正定也在下节直接给出。

固定任意 $0<\tau<1$，先取偶周期热力学及格距极限，最后送 $m\to\infty$。则
$$
 \boxed{\qquad
          D(h,k)\longrightarrow G_{hk},\qquad
          A(k,h)/\tau\longrightarrow G_{hk}
                             \qquad\text{于 }L^2(\mathbb P(\cdot\mid m)).
        \qquad}                                                      \tag{1}
$$
收敛对逐边定向分配一致，分配可依赖平面外真实坐标 $y$。不固定 $m$，改在[电荷表原律](fourier.md#有限图的系数)下最后送 $\tau\uparrow1$ 时也有 (1)，此时可在 $m=0$ 取 $D=0$。这里是对每个确定测试的结论，没有要求总变差收敛。

## 实根和比值

以下先取双向都正的分配，故给定 $y$ 后除去零测集，所有总和非负的电荷表都可达。只在平面内的磁端输入取
$$
            b_i(t)=b_i(1+t h_i/\sqrt m),\qquad
            R_t=\frac{C_n(b(t))}{C_n(b)},\qquad
            V_k(t)=\sum_i k_i b_i\frac{C_{n+e_i}(b(t))}{C_n(b(t))}.
$$
$V_k(t)$ 外面的 $b_i$ 固定不动，分子分母里的磁端都作扰动，$y$ 密度中的外部指数不改。这里 $t$ 取实数且固定，$m$ 足够大。

由齐次实稳定性，多项式 $C_n(zb+bh)$ 的 $m$ 个根 $\lambda_l$ 全在 $[-\|h\|_\infty,\|h\|_\infty]$。先取 $b$ 各处严格正，用稳定性和同号点的正性即可。$b$ 允许零点时作逼近，因首项系数 $C_n(b)>0$，次数不降。由齐次性
$$
      R_t=\prod_{l=1}^m(1-t\lambda_l/\sqrt m),\qquad
      D(h,h)=\frac1m\sum_l\lambda_l^2 .
$$
故一致有
$$
       0\le R_t R_{-t}\le1,\qquad
       R_t R_{-t}=\exp\{-t^2 D(h,h)+O_{t,h}(1/m)\}.                   \tag{2}
$$
还有逐表估计
$$
          V_k(t)=V_k+\frac t{\sqrt m}A(k,h)
                              +O_{t,h,k}(V_1/m).                   \tag{3}
$$
为证 (3)，对每个 $b_i>0$ 考虑
$$
           g(z)=\frac{C_n(zb+bh)}{C_{n+e_i}(zb+bh)}
                   =\frac{\partial_i C_{n+e_i}}{C_{n+e_i}}(zb+bh).
$$
其极点皆在同一实区间，且在上半平面虚部非正。确实在严格正的 $b$ 时，对任意上半平面的 $z$，将分母多项式的该点再沿 $e_i$ 平移，所有平移参数的根在闭下半平面，故对数导数有此符号。一般用连续性。
因为在无穷远为一阶衰减，部分分式必为 $\sum_l a_l/(z-\eta_l)$，$a_l>0$。高于一阶的极点在上半圆上会使虚部变号。于是
$$
    \frac{C_{n+e_i}(b(t))}{C_n(b(t))}
       \frac{C_n(b)}{C_{n+e_i}(b)}
       =\left(\sum_l \frac{a_l}{\sum_j a_j}
                                 \frac1{1-t\eta_l/\sqrt m}\right)^{-1}.
$$
截到一次后的余项至多 $C_{t,h}/m$，一次项由[插入的导数 (1)](coupling.md#固定一张表)恰给 (3) 中所示的值。

## 两个有扰动的系数

先设 $a_h=0$，置
$$
      \rho=1+\frac{st}m G_{hh},\qquad
      a_{k,t}=a_k+\frac t{\sqrt m}G_{kh},\qquad
      Y_t=\sqrt m(V_k(t)/\tau-a_k).
$$
以下箭头表示先固定 $m,s,t,\tau$ 后取热力学及格距极限。重复[两个 Fourier 系数的内积 (4)](coupling.md#固定磁端数的矩)，有
$$
 \begin{aligned}
     \mathbb E_m R_s R_t
          &\longrightarrow \rho^m,\\
     \mathbb E_m R_s R_t V_k(t)/\tau
          &\longrightarrow a_{k,t}\rho^m,\\
     \mathbb E_m R_s R_t V_k(s)V_k(t)/\tau^2
          &\longrightarrow a_{k,s}a_{k,t}\rho^m
                                  +\frac{G_{kk}}{m+1}\rho^{m+1}.
 \end{aligned}                                                       \tag{4}
$$
具体地，$R_t C_n$ 和 $R_t V_k(t) C_n$ 分别对应
$L(t)^m/m!$ 和 $\bar L_k L(t)^{m+1}/(m+1)!$，其中 $L(t)=L+tL_h/\sqrt m$，仍省略共同的定向边指数。两侧取内积，在极限里恰用协方差 $\tau G_{ab}$ 的圆对称复高斯线性读数 $L_a$。因 $a_h=0$，$L(s),L(t)$ 的配对值为 $\tau\rho$。最后一式要么两枚外部 $L_k$ 互配，要么各接到另一种荷的一枚 $L$，这给出两项。固定 $m$ 时数值极限不依赖定向。

由 (2) 和 (4) 首式取 $s=-t$，再送 $m\to\infty$，得
$$
               \mathbb E_m e^{-t^2D(h,h)}
                                \longrightarrow e^{-t^2G_{hh}} .
$$
因 $0\le D(h,h)\le\|h\|_\infty^2$，这给出 $D(h,h)$ 二阶均方收敛。无需先设 $a_h=0$ 也可以直接计算，此时 $s=-t$ 仍使配对中的一次项相消。故极化给出 (1) 的第一项。

## 正测度的限制

仍取 $s=-t$。将 (4) 合并，固定 $m$ 先有
$$
        \mathbb E_m R_t R_{-t}Y_t Y_{-t}
             \longrightarrow
              \rho^m\left(\frac m{m+1}\rho G_{kk}-t^2 G_{kh}^2\right).
                                                                    \tag{5}
$$
这里没有要求 $a_k=0$。

置 $B=A(k,h)/\tau$。由 (3)，
$$
       Y_t=Y_0+tB+O_{t,h,k}\left(m^{-1/2} V_1/\tau\right).
$$
$Y_0$ 的二阶矩上极限至多 $G_{kk}$，$V_1/\tau$ 的二阶矩上极限至多 $1+1/(m+1)$。又 $|B|\le\|h\|_\infty\|k\|_\infty V_1/\tau$。故在 (5) 中将 $Y_tY_{-t}$ 替换为 $Y_0^2-t^2 B^2$ 的最终误差为零，使用了 $R_t R_{-t}\le1$。

沿使 $\mathbb E_m B^2$ 有极限的一列取限，记此极限为 $b_2$。$\mathbb E_m B\to G_{kh}$，故 $b_2\ge G_{kh}^2$。因 $V_1/\tau\to1$ 于二阶均方，$B^2$ 一致可积，故
$$
              \mathbb E_m R_t R_{-t} B^2
                                 \longrightarrow b_2 e^{-t^2G_{hh}} .
$$
不对 $Y_0^2$ 作相同断言。改取 $Y_0^2$ 加权的 $D(h,h)$ 分布的有限测度弱极限 $\mu$，其支撑在固定紧区间内。由 (2)、(5) 在 $s=-t$ 处给出
$$
      \int e^{-x z}\,d\mu(z)
                =e^{-xG_{hh}}\big[G_{kk}+x(b_2-G_{kh}^2)\big],
                                 \qquad x=t^2\ge0 .                  \tag{6}
$$
在 $x=0,1,2$ 使用 Cauchy 即有
$$
          [G_{kk}+(b_2-G_{kh}^2)]^2
                      \le G_{kk}[G_{kk}+2(b_2-G_{kh}^2)] ,
$$
所以 $b_2=G_{kh}^2$。取这三个值就够，故上文的逐层取限可只对有限多项测试作对角选择。这得到了 $a_h=0$ 时的第二项。一般 $h$ 减去 $a_h$，再用 $A(k,1)=V_k$ 及[边缘方差 (5)](coupling.md#高斯反设的后果)即得。

## 定向和磁端数

以上估计对双向正分配一致。对一般分配，在每条边两方向匀分与所给分配间取凸组合，使前者的系数趋零。固定图上，$C_n$ 和用到的固定阶导数全部连续。故将 (1) 的两份平方误差乘回 $C_n^2$ 用 Fatou 即可把上界传给一般分配，因 $C_n=0$ 的表原律不读。最后约去与定向选择无关的总质量。

取原律 $\mathbb P$，固定 $\tau$ 时格距极限后 $m$ 的质量为 $(1-\tau)\tau^m$。固定 $\tau$ 的级数尾按[边缘估计](coupling.md#高斯反设的后果)受控。$D$ 总量至多一，$A$ 的总量为 $V_1$。并且 (2)–(6) 中完成格距极限以后的上界都与 $\tau$ 无关，因 $V_k$ 和 $A(k,h)$ 都已除以 $\tau$。所以对固定 $m$ 的平方误差上极限可取一致有界且随 $m\to\infty$ 趋零的上界。按上述几何分布求和再送 $\tau\uparrow1$，即得末项结论。
