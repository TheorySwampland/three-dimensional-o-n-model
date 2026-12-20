# 从格点反射到二点密度上界

给出[分离旋转 (4)](angular.md#分离密度和插入链)所需的点态估计。只用二点核非负及反射正性，不要求不同点的同侧比较，也不要求相关可和。

令 $\phi_x$ 为三维格点上的实平稳场，二阶矩有限，$g(x)=\mathbb E(\phi_0\phi_x)\ge0$。假定其二点内积对坐标整面、半整面和所有面对角整面反射正。即将一侧的有限实线性组合在面上反射，与原组合的期望乘积非负。写
$$
          X_l=\sum_{|y|_\infty\le l}g(y),\qquad
          B(l)=\sup_{|x|_\infty\ge l} g(x).
$$
则有绝对常数 $C$ 使
$$
                   \boxed{\quad B(l)\le C X_l/l^3,\qquad l\ge1 .\quad} \tag{1}
$$
在任意有限 $N$ 的内部正交不变态取 $\phi_x=\sqrt N s_x^1$ 就是点积二点核。此处 $l$ 取整数。

## 一步差分

令 $v$ 为带任意符号的坐标或面对角向量，$d=v\cdot v\in\{1,2\}$。设 $m=x\cdot v\ge8$。取 $a=\lfloor m/2\rfloor,k=\lfloor m/8\rfloor$。关于 $y\cdot v=a$ 的反射 $\theta$ 为格点反射。反射内积取在 $y\cdot v\ge a$，令 $T$ 为正移 $v$。则 $T$ 对称，且二次型非负，因为半步转移所用的反射面 $y\cdot v=a-d/2$ 仍是允许的格面。对称性和有界平移矩给压缩性。具体地 $\|T^jF\|^2\le \|F\|\|T^{2j}F\|$，右端后一范数对给定 $F$ 有界，迭代即得。故 $T$ 在商去零空间后是正自伴压缩。

取 $P=\phi_{\theta 0},\ Q=\phi_{x-kv}$。由定义
$$
  g(x)-g(x+v)=\langle P,(1-T)T^k Q\rangle_\theta .
$$
两个反射平方范数分别为
$$
      g\big((2a/d)v\big),\qquad
      g\big((2(m-a-kd)/d)v\big).
$$
两位移的最大范数均至少 $m/4$。又 $0\le (1-T)T^k\le I/(k+1)$，因对 $j=0,\ldots,k$ 求和得 $I-T^{k+1}\le I$，各项非负且不增。于是
$$
       |g(x+v)-g(x)|\le\frac8m B(\lfloor m/4\rfloor).               \tag{2}
$$
这是[任意块最大相关的一步估计](../continuity/maximal.md#从大盒方差到两块)中只保留点读数的版本。无需 $g$ 沿一般方向单调。

## 小盒平均和吸收

固定 $0<\delta<1/40$，$l\ge16$，取 $p=\lfloor\delta l\rfloor$。给定 $|x|_\infty\ge l$，选带符号坐标向量 $e$ 使 $x\cdot e\ge l$。再取两根其余坐标的带符号单位向量 $e',e''$，使对应投影都非负。任一 $|z|_\infty\le p$ 可用 $e,e+e',e+e''$ 三个向量和它们的负向走至，步数至多 $5p$。路上各点在三个正向上的投影均至少 $l-10p\ge l/2$。倒行时在较低端使用 (2)。故
$$
            |g(x+z)-g(x)|\le80\delta B(\lfloor l/8\rfloor).
$$

任意远移的小盒的 $g$ 之和也能在原点控制。令 $D=Q_p$。对 $|z|_\infty\le p$ 有 $|D\cap(D+z)|\ge |D|/8$。所以由非负性、平移与 Cauchy，
$$
 \begin{aligned}
   \frac{|D|}8\sum_{z\in D}g(x+z)
      &\le\mathbb E\left[\sum_{u\in D}\phi_u\sum_{v\in D}\phi_{x+v}\right]\\
      &\le\mathbb E\left(\sum_{u\in D}\phi_u\right)^2
       \le |D|X_{2p}.
 \end{aligned}
$$
结合 $2p\le l,\ |D|\ge(\delta l)^3$，对所有 $x$ 取上确界得
$$
     B(l)\le 8\delta^{-3}X_l/l^3+80\delta B(\lfloor l/8\rfloor).
$$
先定 $\delta$ 使 $80\delta\,16^3\le1/2$。对 $l\ge16$，$\lfloor l/8\rfloor\ge l/16$，故用 $X_{\lfloor l/8\rfloor}\le X_l$ 直接强归纳得 (1)。起始步用 $B(l)\le g(0)\le X_l$。若 $p=0$，小盒就是单点，上式照样成立。

## 任意格距的二点测度

再设 $X_L/L^2\le C_0 X_l/l^2$ 当 $L\ge l\ge1$，且 $g(0)>0$。任给 $a\downarrow0$，置 $n=\lfloor 1/a\rfloor$。若 $a\le1/2$，对不同格点 $x,y$ 写 $\rho=a|x-y|_\infty$。由 (1) 得
$$
       \frac{g(x-y)}{n^3X_n}
          \le C a^6\big(\rho^{-3}+\rho^{-1}\big).
$$
确实 $|x-y|_\infty\le n$ 时用 $X_{|x-y|_\infty}\le X_n$，反之用滑动比较，且 $1/2\le an\le1$。对任意非负、紧支在两点距离大于 $r>0$ 处的连续测试，乘以上式再求和，右侧是普通六维 Riemann 和。故任一极限测度在该开集上至多为 $C(r^{-3}+r^{-1})$ 倍体积。欧氏距离只改绝对常数。这个结论允许对角质量。
