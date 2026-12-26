# 用可求和的两种点权控制任意剂量表

**研究推导，待复核。** 三维最近邻零场铁磁 XY，取 $\beta_\chi$ 的全格自由态。写 $G(v)=\langle z_0\bar z_v\rangle$，$K(v)=\langle z_0^2\bar z_v^2\rangle$，$g(l)=G(le_1)$，$b_l=\sqrt{K(le_1)}$，$Y_R=\sum_{Q_R} K$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。本页给[二荷实剂量的连续估计](../../non-gaussianity/radiallaw/charge.md)选取两组依赖位置的点权。目的是只付实际的平方和 $Y_R$，不要求 $b_l$ 从 $R$ 往回有严格小于 $3/2$ 的幂次上盖。

固定 $R\ge1$，取 $w\ge0$ 支在 $Q_R$，$\|w\|_2\le Y_R^{-1/2}$。设
$$
 r(x,y)=\min(R,\max(1,|x-y|_\infty)),\qquad
 D(l)=\max_{1\le j\le l}(j/l)^\rho\sqrt{g(j)},\qquad
 B(l)=\max_{1\le j\le l}(j/l)^\rho b_j ,
$$
其中固定 $3/2<\rho<3$。要用的两组权 $D_x(l),B_x(l)$ 分别不小于 $D(l),B(l)$，都有固定上界，关于 $l$ 递减，缩短到 $l'\le l$ 至多增加 $(l/l')^\rho$ 倍。下文的递减允许取等号。

## 需要的两件事

* **加一枚双荷。** 一张表 $P$ 有至多四个中心，分别为普通端或双荷端，均在 $Q_R$。以 $l_i$ 表示第 $i$ 个中心到其余中心的最小 $r$，孤立时取 $R$。定义
  $$
        W(P)=\prod_{\rm 普通}D_{x_i}(l_i)
              \prod_{\rm 双荷}B_{x_i}(l_i).
  $$
  在位置 $y$ 增添一枚双荷记为 $P_y$。有
  $$
             \sum_{y\in Q_R}w_y W(P_y)\le C W(P).                  \tag{1}
  $$
* **选辅助偶极。** 给定任意足够大的固定 $L$。对中心 $x$ 和充分大的距离 $l\le R$，可取 $v\in Q_R$，$1\le r=|x-v|_\infty\le l/16$，令 $A=G(x-v)$，使
  $$
   \begin{aligned}
    A&\ge L D_x(l)^2,\qquad D_x(r)+D_v(r)\lesssim \sqrt A,\\
    [B_x(r)+B_v(r)]D_x(l)&\le C_L \sqrt A\, B_x(l),\\
    D_v(l)&\lesssim D_x(l).
   \end{aligned}                                                    \tag{2}
  $$
  距离的固定下限及 (1) 中常数可依赖 $L$。第一行第二项和第三行的隐常数可取与 $L$ 无关。$L$ 在选权前给定。

## 平方和和极大平均

有
$$
            \sup_x\sum_{y\in Q_R} B(r(x,y))^2\lesssim Y_R.            \tag{3}
$$
事实上每一二进距离 $2^j$ 对左侧的贡献至多常数乘
$$
   \sum_{k\le j} 2^{3k} b_{2^k}^2\, 2^{-(2\rho-3)(j-k)}
                         \quad (0\le k\le j).
$$
在外层截断到 $R$ 的点数也至多 $C R^3$。因 $2\rho>3$ 可以求和，$\sum 2^{3k} b_{2^k}^2\lesssim Y_R$ 用[荷二的位置比较](../../switch/visit/macro.md)。同样的平方和界适用于 $|x-y|_\infty\le2R$ 的整个卷积核。

在 $Q_R$ 上令 $M$ 表示非负表的中心立方体极大平均，表向外补零，半径可取从零到 $2R$ 的整数。$\|M h\|_2\le C\|h\|_2$。简证是对 $Mh>t$ 的每个中心选一个平均超过 $t$ 的盒。由大到小保留与此前所留盒不交的盒，三倍放大后覆盖全部中心。每个保留盒内 $h>t/2$ 的部分贡献超过 $t/2$ 乘盒大小，故
$$
      |\{Mh>t\}|\le\frac C t\sum_{\{h>t/2\}}h .
$$
乘 $2t$ 积分即得。$M$ 保序、次可加，且每个 $x$ 的最大平均由某一行非负系数给出，行和至多一。

## 双荷的附加项

令
$$
 \begin{aligned}
    (T H)(x)&=\sum_y w_y B(r(x,y))H(y),\\
    B_0(x)&=B(R)+\sum_y w_y B(r(x,y))^2 .
 \end{aligned}
$$
由 (3)，$T$ 在 $\ell^2$ 上范数至多固定常数，按列的二范数和 $\sum w_y|H(y)|$ 估计即可。又有 $\|B_0\|_2\lesssim\sqrt{Y_R}$，因为卷积核 $B^2$ 的一范数为 $O(Y_R)$，常数项由同一界控制。

固定足够大的 $a>2$ 使 $(M+T)/a$ 的二范数上界小于 $1/2$。从零开始递推 $u\gets B_0+(M u+T u)/a$，由单调性及二范数上界得到不动点 $u$，有
$$
 \begin{aligned}
   &\|u\|_2\lesssim\sqrt{Y_R},\qquad Mu\le a u,\qquad
     \sum_y w_y [B(r(x,y))+u(y)]\lesssim1,\\
   &\sum_y w_y B(r(x,y))[B(r(x,y))+u(y)]\lesssim u(x).
 \end{aligned}                                                       \tag{4}
$$
还有 $\|u\|_\infty\lesssim1$。确实第三个界控制了 $B_0+Tu$，而 $\|Mu\|_\infty\le\|u\|_\infty$ 可以吸收。

## 普通端的附加项

取小常数 $\eta>0$，稍后依 $L$ 选定。令
$$
       v_0(x)=\sum_y w_y D(r(x,y))[B(r(x,y))+u(y)],\qquad
       v_*(x)=\eta\sum_{k\ge0}(2a)^{-k}M^k v_0(x).
$$
则 $v_0$ 一致有界，$Mv_*\le 2a v_*$，$v_*\ge\eta v_0$。取
$$
          B_x(l)=\max(B(l),u(x)),\qquad D_x(l)=\max(D(l),v_*(x)).
$$
先证明 (1)。空表用 (4)。否则对每个 $y$ 选一枚最近的旧中心 $x$，其余中心的旧距离至多缩短一半，计价至多增加固定倍数。位置 $x$ 的权增加的倍数至多为
$$
  1+\frac{B(r(x,y))}{u(x)}
       \quad\text{或}\quad
  1+\frac{D(r(x,y))}{v_*(x)} .
$$
零表 $w=0$ 可单独忽略。新双荷至多付 $B(r(x,y))+u(y)$。按所选旧中心求和，分别用 (4) 及 $v_*\ge\eta v_0$ 得到 (1)。

需要核实的是，给普通端增加了 $v_*$ 以后仍能在相应距离上选到足够强的偶极。对每个 $x$ 存在 $1\le j\le R$ 上的非负权 $\pi_x(j)$，满足
$$
       \sum_j\pi_x(j)\le C,\qquad
       \sum_j\pi_x(j) B(j)\le C u(x),\qquad
       \sum_j\pi_x(j) D(j)=v_*(x)/\eta.                             \tag{5}
$$
事实上给定 $x,k$，把 $M^k v_0(x)$ 中每一步达到最大平均的行固定下来，得到一行非负权 $\mu_k$，总和至多一。$\sum_z\mu_k(z)u(z)\le M^k u(x)\le a^k u(x)$。将
$$
        (2a)^{-k}\mu_k(z)w_y[B(r(z,y))+u(y)]
$$
按照 $j=r(z,y)$ 合并，再对 $k$ 求和，用 (4) 即得 (5)。该构造只给距离选权，新偶极仍在 $x$ 附近选点。

## 从权选到实际格点

固定中心 $x$ 和距离 $l$。若 $D(l)\ge v_*(x)$，取 $m=l$。否则由 (5) 可以找到 $m<l$，使
$$
   D(m)\ge c\,v_*(x)/\eta,\qquad
   \frac{B(m)}{D(m)}\le C'\eta\,\frac{u(x)}{v_*(x)} .                 \tag{6}
$$
的确在 (5) 末和中，违反第一式处的贡献至多 $cC\,v_*(x)/\eta$，违反第二式处至多 $(C/C') v_*(x)/\eta$。预先取 $c$ 小、$C'$ 大。只要 $\eta<c$ 就有 $m<l$，因为此时 $D(m)>D(l)$。

取 $\kappa\in(0,1/32)$，$l\ge2/\kappa$。若 $m\ge2/\kappa$，置 $s=\lfloor\kappa m\rfloor$。令 $r_0$ 是 $D(s)$ 的一个取值点，则
$$
   \sqrt{g(r_0)}=D(r_0)=(s/r_0)^\rho D(s),\qquad
   D(s)\gtrsim\kappa^{-1/2} D(m),\qquad
   \frac{B(r_0)}{D(r_0)}\le C_\kappa\frac{B(m)}{D(m)} .             \tag{7}
$$
其中第二式正是[偶极选距 (6)](../../non-gaussianity/radiallaw/charge.md#辅助偶极的选择)所用的轴值比较，$g(v)\le C(u/v)g(u)$ 于 $1\le u\le v$；对 $D(m)$ 的取值点先缩小 $\kappa$ 倍，不足一时用一。第三式由 $B(r_0)\le(m/r_0)^\rho B(m)$。若 $m<2/\kappa$，只能是 (6) 的情形，直接取 $r_0=1$，仍有 (7) 的末式且 $D(r_0)\ge D(m)$。先选 $\kappa$ 足够小，再选 $\eta$ 足够小，使两种情形均有
$$
        g(r_0)\ge L D_x(l)^2,\qquad
        B(r_0)D_x(l)\lesssim_L D(r_0) B_x(l).
$$

在 $Q_R$ 内选 $v$ 满足 $r_0/16\le |x-v|_\infty$ 及 $|x-v|_1\le r_0$。这样的格点至少有 $c_1 r_0^3$ 个，有界小半径可用轴邻点。由 $Mu(x)\le a u(x)$ 和 $Mv_*(x)\le2a v_*(x)$，可同时要求 $u(v)\le C u(x)$，$v_*(v)\le C v_*(x)$。此处常数只用固定比例 $c_1$ 及 $a$。位置比较给 $G(x-v)\ge g(r_0)$，各径向权从 $r_0$ 到实际 $r$ 至多损失固定倍数。这就得到 (2) 的全部要求。特别地，辅助点不能随意固定在某一根轴上，最后一次按位置取点保留了不等权所需的上界。
