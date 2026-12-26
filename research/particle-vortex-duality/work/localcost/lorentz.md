# 三次小源下磁通的统一弱三半次估计

**条件引理，研究推导待复核。** 这里只处理[连续实磁密度费用](../convex/constant.md#结论)的变分问题。先把荷测度磨光，不对正则化半径作任何限制。

## 结论

固定实质量平方平移 $t$，假设[小源条件](../match/conformal.md#极限和命题) $G(t,H)\sim c_*|H|^3$ 于 $H\to0$，$c_*>0$。取 $T\ge1$，置
$$
 \begin{aligned}
   A_T(v)&=T^3 A(t,v/T^2),&
   G_T(z)&=T^3 G(t,z/T),\\
   b_T(r)&=r\min(r,T),&
   d_T(r)&=r b_T(r).
 \end{aligned}
$$
$A_T,G_T$ 互为凸共轭。在全空间取光滑紧支中性实荷密度 $\rho$ 和实 Schwartz 一形式 $F$。令 $v$ 为
$$
        \min_{\operatorname{div}v=\rho}
                           \left\{\int A_T(v)-v(F)\right\}         \tag{1}
$$
的任一极小场，$Z=\nabla A_T(v)$。存在 $u\in W^{1,2}_{\rm loc}$ 使 $Z=F+\nabla u$。以
$$
       \|v\|_{p,\infty}=\sup_{s>0} s\,|\{|v|>s\}|^{1/p}
$$
计，若 $F=0$ 则
$$
          \boxed{\ \|v\|_{3/2,\infty}\le K\|\rho\|_1 .\ }          \tag{2}
$$
一般有
$$
    \|v\|_{3/2,\infty}+\|b_T(|Z|)\|_{3/2,\infty}
                                      \le K_{\|\rho\|_1,F} ,       \tag{3}
$$
右边在有界总变差和有界 Schwartz 族上一致，不依赖 $T$、密度高度或支撑直径。

## 凸结构

小源条件经对偶给 $A(t,v)\sim a_*|v|^{3/2}$ 于零，$a_*=2/(3\sqrt{3c_*})$。由 Maxwell 下界与[高值增长 (1)](growth.md#结论)，
$$
       A_T(v)\asymp |v|^{3/2}+T^{-1}|v|^2,\qquad
       G_T(z)\asymp d_T(|z|).
                                                                    \tag{4}
$$
第二式上界分别用第一式两项的共轭，下界可用沿 $z$ 方向长度为小常数乘 $b_T(|z|)$ 的试值。所有可比常数与 $T$ 无关。因 $G$ 在非零点为正，[双副本二差 (5)](../convex/constant.md#导数与平台)给 $A_T$ 处处可微。用凸性和二差，对所有 $v_i\in\partial G_T(z_i)$ 有
$$
 \begin{aligned}
       |v_i|&\asymp b_T(|z_i|),\\
       (v_1-v_2)\cdot(z_1-z_2)
                 &\ge 4G_T((z_1-z_2)/2)\ge c d_T(|z_1-z_2|).
 \end{aligned}                                                       \tag{5}
$$
第一式用 $v_i\cdot z_i\ge G_T(z_i)$ 及从 $z_i$ 沿 $v_i$ 方向再走 $|z_i|$ 的差商，原点用导数零。第二式合并从两端到中点的支撑不等式。

(1) 在 $L^{3/2}\cap L^2$ 有极小值，因为光滑源的 Coulomb 场在该空间，(4) 及弱下半连续性给紧性。对紧支无散光滑方向作变分得 $\operatorname{curl}(Z-F)=0$，故有上述 $u$。确实 $Z$ 属于 $L^3+L^2$，由 (5) 及 $v\in L^{3/2}\cap L^2$。该变分也可取任一同空间的无散方向，直接由 $\nabla A_T(v)$ 的 $K(\sqrt{|v|}+T^{-1}|v|)$ 界积分差商。下两节先取 $F=0$。

## 在有源球中比较

设 $B$ 是半径 $r$ 的球，$\lambda>0$，并有
$$
       \fint_B b_T(|\nabla u|)\le M\lambda,\qquad
                  \int_B|\rho|\le\varepsilon r^2\lambda ,
                      \qquad 0<\varepsilon\le1.                    \tag{6}
$$
取 $\alpha>0$ 使 $b_T(\alpha)=\lambda$。将球化为单位球，写 $U(y)=u(x_B+ry)/(r\alpha)$，$g(z)=G_T(\alpha z)/(\alpha\lambda)$，$\nu(y)=v(x_B+ry)/\lambda$。则 $\nu\in\partial g(\nabla U)$，$\operatorname{div}\nu$ 的一次范数至多 $\varepsilon$。记
$$
             b(s)=b_T(\alpha s)/\lambda,\qquad d(s)=s b(s).
$$
这正是[无源球 (1)](homogeneous.md#结论)的 $S=T/\alpha$，$g$ 满足同一增长和 (5) 的强单调性，常数一致。

取与 $U$ 同迹的 $U^0$ 极小化 $\int_{B_1}g(\nabla U^0)$。存在无散 $\nu^0\in L^2(B_1)$，$\nu^0(y)\in\partial g(\nabla U^0(y))$ 几乎处处。固定 $S$ 时由大值二次增长有原问题的极小值。对 $L^2$ 向量场的连续凸积分在 $\nabla U^0$ 的方向导数为连续次线性函数，在 $W^{1,2}_0$ 梯度上非负。将此子空间上的零泛函按该方向导数延拓，所得向量场为积分的次梯度，再逐集合取常量试增量给出点态判据。这一选取不要求 $g$ 可微。

以 $U-U^0$ 截至 $[-k,k]$ 的函数测试两份散度之差，得到
$$
          \int_{\{|U-U^0|<k\}}d(|\nabla U-\nabla U^0|)
                                                  \le K k\varepsilon .
                                                                    \tag{7}
$$
记 $D=U-U^0$。因 $s^2\le1+d(s)$，零边值 Sobolev 不等式给
$$
         |\{|D|\ge k\}|\le K k^{-6}(1+k\varepsilon)^3.
$$
对 $t\ge1$，若 $b(s)>t$ 则 $s>\sqrt t$，从而 $d(s)>t^{3/2}$。取 $k=t^{3/8}$，由 (7) 得
$$
          |\{b(|\nabla D|)>t\}|\le K t^{-9/8}.
$$
在每个固定 $t>0$，也有 $b(s)>t\Rightarrow d(s)>c_t>0$ 一致，故先送 $\varepsilon\downarrow0$ 再送 $k\to\infty$ 可使该测度趋零。按水平集积分，
$$
       \int_{B_1} b(|\nabla D|)\le\omega(\varepsilon),
                              \qquad \omega(\varepsilon)\to0 .     \tag{8}
$$
由 $b(x+y)\le4[b(x)+b(y)]$，(6)、(8) 给 $\int_{B_1} b(|\nabla U^0|)\le K_M$。因此[无源球 (2)](homogeneous.md#结论)给出某个 $q>3/2$ 及
$$
                   \int_{B_{1/2}} b(|\nabla U^0|)^q\le K'_M.
                                                                    \tag{9}
$$

## 全空间的水平集

记 $H=b_T(|\nabla u|)$，$\mathcal M$ 为中心球极大算子，
$$
        N(x)=\sup_{r>0}r^{-2}\int_{B(x,r)}|\rho|.
$$
由五倍覆盖，$\|N\|_{3/2,\infty}\le K\|\rho\|_1$。在 $N>s$ 的任意紧子集选不交球，半径平方和至多 $\|\rho\|_1/s$，五倍球体积和至多这份界的三半次乘常数。又 $H\asymp |v|\in L^{3/2}$，所以 $\mathcal M H\in L^{3/2}$，下文取上确界前已知有限。

将开集 $\Omega_\lambda=\{\mathcal M H>\lambda\}$ 作 Whitney 立方分解，立方边长与到补集距离可比。对每只立方 $Q$，取以其中心为心、半径 $r$ 为足够大固定倍边长的球 $B$。$\fint_B H\le M\lambda$，由附近补集点作中心的可比大球即得。对 $Q$ 内任一点，超出 $\frac12 B$ 的中心球平均至多 $K_0\lambda$，理由相同。若 $Q$ 有一点满足 $N\le\varepsilon\lambda/4$，则 $\int_B|\rho|\le\varepsilon r^2\lambda$，故可用 (6)。对 $A>2K_0$，在 $\frac12B$ 上按
$$
              H/\lambda\le4 b(|\nabla D|)+4b(|\nabla U^0|)
$$
作局部分解。将右边各项在此球外补零，按 (8) 用弱一次极大估计，按 (9) 用 $q$ 次极大估计，得
$$
    |\Omega_{A\lambda}\cap Q|
            \le K\left[A^{-1}\omega(\varepsilon)+A^{-q}\right]|Q|.
$$
不含指定点的立方全落在 $N>\varepsilon\lambda/4$ 中。加总并乘 $(A\lambda)^{3/2}$ 后取 $\lambda$ 上确界，先使 $K A^{3/2-q}<1/4$，再使 $K A^{1/2}\omega(\varepsilon)<1/4$。吸收同一上确界即得 (2)。

## 加实窗

取任一 $F=0$ 的极小场 $v_0$，相应 $Z_0=\nabla A_T(v_0)$。在两份极小值处都以 $v-v_0$ 作变分，用 (5) 得
$$
     c\int d_T(|Z-Z_0|)
        \le \int(v-v_0)\cdot(Z-Z_0)
        =\int(v-v_0)\cdot F .
$$
由 (5) 右边至多 $K\int |F|[|v_0|+b_T(|Z-Z_0|)]$。第一项由 (2) 在任意有界 Schwartz 族上一致有限，可按单位球和倍径壳取上确界估计。第二项用 $b_T^{3/2}\le d_T$ 及 Young 吸收，余下至多 $K'\|F\|_3^3$。因而 $b_T(|Z-Z_0|)$ 有统一强 $L^{3/2}$ 界，结合 (2)、(5) 即为 (3)。
