# 只在一个切口旁限制两端，把整盒误差换成实际端点的分布

研究推导，待复核。取[场路宽度](width.md)的真实三、四分量图，允许 $q,h\ge0$。下文的 $S=\chi_q$ 始终在当前图测量，其余用[两端包络](double.md)的 $k,p,w,r,t,\chi_2=\sum p_x$。不要求接近 $\beta_*$。置
$$
      \mathcal R=\sum_x k_x(r_x^2+t_x^2),\qquad
      H=\sum_x w_x\asymp S\,\mathbf E D .
$$
$\mathbf P$ 是一枚活动腿在零、另一枚对全部位置求和的路律。对任一 $0\le a_x\le1$，置
$$
      K(a,a)=\sum_{x,y}a_x k_{x-y}a_y,\qquad
                          \ell=\mathbf E D .
$$
给出仅用两根最强空轴的单侧估计，对任意 $T\ge2$ 有
$$
 \boxed{\qquad
   \mathbf E[D\,\mathbf 1_{\{D\ge T\}}]
       \le \frac C S\sum_x(1-a_x)w_x+
           \frac C T\left[S\mathcal R+
                          \frac{\chi_2}{S}K(a,a)\right].
                \qquad}                                           \tag{1}
$$
常数一致于有界参数、普通强度正紧段。特别 $a$ 只用一个远端分布 $w/H$ 选择。没有在三个标记之间要求两两接近，也不用限制路径的直径。

## 路上的两枚编号

每条路的每一步 $i\to j$ 赋权 $a_{v-i}a_{v'-i}$，$v,v'$ 为原来的两个端点，令 $D_a$ 为这些权的和。可在两个端点都求和后按 $VS$ 归一，因为权对平移不变。切下该步，给两段分别标 $X,Y$。用 $1-a_x a_y\le1-a_x+1-a_y$ 和[单枚标签移动](triangle.md#沿路长度的二阶矩)得
$$
               \mathbf E(D-D_a)\le \frac C S\sum_x(1-a_x)w_x .
$$
这里只移动切口的标签 $j$ 到 $i$，原端点的权保持不动。

再给每个加权步配另一枚不同的任意步，标第一枚为 $i\to j$，另一枚为 $x\to y$。沿路的先后顺序可以任选，共两种。切出三段，用
$$
      f=e_i+e_j,\qquad g=e_x+e_y,\qquad b_z=a_{z-i}
$$
的三条指定路 $T(f,g,b)$ 作上界。这里 $f,g$ 都是两个割口端的和，故无须对指定三路接法直接作标签移动。由[两空轴三路比较 (1)](pair.md)，
$$
       T(f,g,b)
         \le C\left[
              \frac{w_{x-i}^2}{k_{x-i}}
             +\frac{p_{x-i}S^2}{k_{x-i}}+p_{x-i} K(a,a)\right].
$$
确实，该比较右端的一、二路项可以将 $b$ 放宽至 $\Sigma$，再移动一个格步上的实标签。只在末项的两条 $b$ 腿彼此相连时保留原来的 $K(a,a)$。普通边的删步系数有统一上界。对所有 $i,x$、两个方向及先后顺序求和，得到
$$
       \mathbf E[D_a(D-1)]
                        \le C S \mathcal R+C\chi_2 K(a,a)/S .
$$
最后用 $D\mathbf1_{\{D\ge T\}}\le D-D_a+2D_a(D-1)/T$ 即得 (1)。

## 实际近临界图

在[两端包络](double.md)的 $u$ 邻域，$S\ge1$ 时，(1) 可写成
$$
   \mathbf E[D\,\mathbf 1_{\{D\ge T\}}]
      \le C\Theta(u)\sqrt{S\sum_{x\notin A}k_x}
          +\frac C T\left[S^2\Theta(u)^2+|A|\chi_2\right]           \tag{2}
$$
对任意点集 $A$ 成立。这里用 $a=\mathbf 1_A$，$K(a,a)\le S|A|$，首项也可保留 (1) 的实际值。由[逐壳估计](shell.md)还有 $\chi_2\le C\Theta(u)^2(\sqrt S+S^2/V)$。特别若 $S^{3/2}\le V$ 且 $|A|\le C S^{3/2}$，则 (2) 右边第二项只需 $C S^2\Theta(u)^2/T$。这个点数是方便的充分条件，在真实临界尺度上可以改用 (1) 的实际加权代价。

## 对异常窄相界的检验

设[宽度测试](width.md)中的 $Q_L L_*\to0$，三分量再假设该处 (4)。则在该处首次 $\ell=A_0 L_*$、$S\le 2S_0$ 的参数上，有固定 $c,c'>0$ 使下列两项至少一项成立。
$$
 \boxed{\begin{aligned}
      &Q_L S\mathcal R\ge c L_* ,\\
      &\text{每个满足 }\sum_x a_x w_x\ge(1-c') H
          \text{ 的 }0\le a\le1\text{ 都有 }
                 K(a,a)\ge \frac{c S L_*}{Q_L\chi_2}.
 \end{aligned}}                                                     \tag{3}
$$
因为那里 $\mathbf E[D\,\mathbf1_{\{D\ge c_0/Q_L\}}]\ge c_1\ell$，在 (1) 取 $T=c_0/Q_L$ 并选足够小的 $c'$ 即得。特别若首项不成立，$w/H$ 的任一质量至少 $1-c'$ 的集合都要有至少 $c L_* /(Q_L\chi_2)$ 个点。

更一般地，对任意一列当前图若
$$
     S\mathcal R\le C\ell^2,\qquad
     \forall\epsilon>0\quad
     \exists a\in[0,1]^V:\quad
          \sum a_x w_x\ge(1-\epsilon) H,\qquad
                  \chi_2 K(a,a)\le C_\epsilon S \ell^2 ,
$$
则 $D/\ell$ 一致可积。按 (1) 先令 $T/\ell$ 充分大再送 $\epsilon$ 到零即可，$\ell$ 有统一正底。这些条件只涉及一、二路量，相比直接假设三条指定路的二阶矩受控，已去除两根空轴时的整盒体积障碍。在真实相界的任意趋近序列上，这两个条件仍未证明。
