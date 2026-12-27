# 由一段斜率的高占比逼出邻近大盒的高均值

研究推导，待复核。这里的体压强只用[大偏移估计 (3)](slope.md#两份误差的使用)，体压强在有界偏移区域可以有平段或不可微处。以下都是连续立方体，$Q_s=(-s,s)^3$。固定 $b>1$，$b_r=b+1/\log r$，$t=\log r$，$\Delta=b_r-b_{16r}\asymp t^{-2}$，$R=r t^A$。固定 $0<\delta<1$ 及任意常数 $C_1,C_2$。

## 结论

在 $Q_R$ 有向量场 $J\in L^1$ 和 Lipschitz 函数 $u$ 满足
$$
 \operatorname{div}J=0,\qquad v=\nabla u,\quad |v|\le C_1 t,\qquad
              \int_{Q_R}G(J,v)\le r^{3-\delta}.
$$
其中 $G(J,v)=\sigma(J)+p(v)-J\cdot v$。固定一个带号坐标向量 $a$，简写 $V=(a\cdot v-B_0)_+$。若
$$
  \fint_{x+Q_{16r}} |J|\le C_2,\qquad
  \fint_{x+Q_{16r}} V\le b_{16r}+\Delta/10
                       \qquad (x\in Q_{3R/4}),                       \tag{1}
$$
则对充分大的固定 $A$ 和再充分大的 $r$，
$$
        \boxed{\quad
         |\{V\ge b_r-\Delta/4\}\cap Q_{2r}|<t^{-5}r^3 .
                   \quad}                                          \tag{2}
$$
特别排除了 $Q_r$ 上均值 $\ge b_r-\Delta/10$。证明中 $C t^C$ 的幂与 $A$ 无关，$C$ 可依赖所列固定常数。$A$ 不用随 $\delta$ 增大。

## 出现一段斜率

若 $|z|\le r$，用 (3) 比较相距 $z$ 的点，对位移差 $u(x+z)-u(x)$ 和散度零的差 $J(x+z)-J(x)$ 作分部积分，取支于 $Q_{6r}$、在 $Q_{4r}$ 为一的非负截断，梯度界 $C/r$，得
$$
  \int_{Q_{4r}} |V(x+z)-V(x)|^2
         \le C t^C \left((|z|/r)r^3+r^{3-\delta}\right).            \tag{3}
$$
用了 (1) 和 $|u(x+z)-u(x)|\le C_1 t |z|$。本页分部积分用紧支 Lipschitz 测试合法，光滑逼近有一致梯度界，几乎处处梯度收敛，$J\in L^1$ 足够。

反设 (2) 失败，置 $s=r t^{-D}$，$D$ 固定且充分大。考察
$$
   \lambda=B_0+(b_r+b_{16r})/2,\quad
   f_h(x)=u(x+ha)-u(x)-\lambda h,\qquad h\ge0 .
$$
在高集上的 $x$，由 (3) 积分 $0<l<2s$，对除去至多 $t^{-5}r^3/2$ 体积的点有
$$
       \int_0^{2s}|V(x+la)-V(x)|^2\,dl\le s\,t^{-12}.
$$
若 $V(x+la)>0$，$a\cdot v(x+la)=B_0+V(x+la)$。若为零，差值 $|V(x+la)-V(x)|$ 有固定正底，$|v|$ 至多 $C_1t$。所以在余下的高点上，几乎处处沿线积分得 $f_h(x)\ge\Delta s/8$，$s\le h\le 2s$。总之
$$
        \int_s^{2s}|\{f_h\ge\Delta s/8\}\cap Q_{2r}|\,dh
                                        \ge s t^{-5}r^3/2.           \tag{4}
$$

另一端取 $H=32r\lceil t^5\rceil$。在 $Q_{2R/3}$ 内恒有 $f_H\le0$。事实上，对通过 $x$ 的轴向段，先在两个垂直坐标各平移 $[-16r,16r]$ 再平均。整个柱正好分为 (1) 中的盒，$a\cdot v\le B_0+V$，故平均 $f_H\le-2\Delta H/5$。移回只花 $C t r$，足够被吸收。类似地，任意半边长 $16r$、中心在 $Q_{2R/3}$ 的盒 $Q$ 上，任意 $0<h<H$ 有
$$
                   \fint_Q f_h\le -2\Delta h/5 ,\qquad
                              |f_h|\le C t h .                      \tag{5}
$$
因此 $\{f_h\le0\}$ 至少占其中 $c t^{-3}$ 比例。

## 两个低端点

当一个端点偏移大时，[强凸比较 (3)](slope.md#两份误差的使用)直接给 $|\nabla f_h|^2$。两个端点都低时，不能逐对得到这个结论。固定 $x$，对 $h$ 在整个区间积分，对每个 $l\ge0$ 有
$$
   \int_0^H \mathbf1_{\{f_h(x)>l\}}
                  (a\cdot v(x+ha)-\lambda)\,dh
                =(f_H(x)-l)_+-(f_0(x)-l)_+=0.                      \tag{6}
$$
等式对几乎处处的 $x$ 成立。若 $|v(x)|< B_0$，在另一端也低的那些 $h$ 上，括号 $\le-b$。其总长度至多 $C t$ 倍于同一超水平集内 $a\cdot v(x+ha)>\lambda$ 的总长度，而在后者 $|\nabla f_h|\ge b$。故记 $g=G(J,v)$，$J'=J(x+ha)$ 等，用两端均低时的粗界 $|\nabla f_h|\le 2B_0$，得到
$$
 \int_0^H\mathbf1_{\{f_h>l\}}|\nabla f_h|^2\,dh
 \le C t^C\int_0^H\mathbf1_{\{f_h>l\}}
                     [(J'-J)\cdot\nabla f_h+2g+2g']\,dh .           \tag{7}
$$
这里的括号处处非负。它必须保留两个同点误差，不能预先省去。

## 超水平集的收缩

取固定八步，$j=0,\ldots,8$，令
$$
   \rho_j=(1/2-j/32)R,\quad l_j=j\Delta s/100,\quad
   A_j=\int_0^H|\{x\in Q_{\rho_j}: f_h(x)>l_j\}|\,dh .
$$
对于 $j<8$，置 $l=(l_j+l_{j+1})/2$。取光滑截断 $\zeta\in[0,1]$ 支于 $Q_{\rho_j-R/128}$，在 $Q_{\rho_{j+1}+R/128}$ 为一，梯度至多 $C/R$。以 $\zeta$ 乘 (7)，用 $\zeta(f_h-l)_+$ 对 $J'-J$ 分部积分，得
$$
 \int_0^H\int\zeta\left|\nabla(f_h-l)_+\right|^2
       \le C t^C\left((H/R) A_j+ H r^{3-\delta}\right).             \tag{8}
$$
解释第一项。被积分的函数至多为
$C t H/R$ 乘 $\mathbf1_{\{f_h>l\}}(|J|+|J'|)$。按边长 $c\Delta s/t$ 的小盒分割，$c$ 足够小。每个碰到此集合且碰到截断支撑的盒全在 $Q_{\rho_j}\cap\{f_h>l_j\}$，因为 $f_h$ 的空间 Lipschitz 常数至多 $2 C_1t$。每个小盒上 $|J|+|J'|$ 积分至多 $C r^3$，除以其体积只是 $C t^C$，故得到 (8)。

以半边长 $16r$ 的盒铺满 $Q_{\rho_{j+1}}$，可向外多铺，仍在截断为一的区域。由 (5) 的零集比例，在每盒上 $(f_h-l)_+$ 的平方积分至多为 $C t^3 r^2$ 乘相应梯度平方积分。这是对减均值的 Poincaré 不等式，再用零集控制均值。于是
$$
     A_{j+1}\le C t^C\left((H/R) A_j+ H r^{3-\delta}\right) ,
$$
因 $r^2/(l_{j+1}-l)^2\le C t^C$。初始 $A_0\le C R^3 H$。代入八次后，初始项至多 $C t^{C-5A}r^3 H$，其余至多 $C t^C H r^{3-\delta}$。先选足够大的 $A$，再增大 $r$，两者均与 (4) 冲突。证毕。
