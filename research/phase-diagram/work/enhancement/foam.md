# 在短热段内插一次仿射因子

研究推导，待复核。假定 $N=3,4$ 有普通图的两键负相关，取[纯热图](coil.md#极小图的两种取法)或[指数链闭包](rind.md#标记端)的最少回路数、最小比值 $r<1$ 的核图。记两标记为 $A=C_{ab},B=C_{cd}$。对任一接触 $a$ 的热臂，长 $t_0$，有常数 $c>0$ 满足下述性质。

* 将热臂的时间改为 $t_0+c s^2$，其中任取一段长度 $s$，两端点积记为 $C$，在该段乘一次 $1+C$。对所有充分小 $s>0$，新图的比值 $\langle AB\rangle/(\langle A\rangle\langle B\rangle)$ **严格小于** $r$。
* 若 $\partial_t\langle B\rangle\ne0$，可取 $c=1$，严格降低量为 $s^4$ 级。

这里按一条边的新核计算回路数。新核未证明可用普通指数链实现，故本结论仅检验这类极小图在扩大核族后的稳定性。

## 热时间上的有号读数

记 $Z_F(t)$ 为带 $F=1,A,B,AB$ 的未归一配分，$u_F(t)=Z_F(t)/Z_F(t_0)$，置
$$
               D(t)=u_{AB}+u_1-u_A-u_B .
$$
则有偶数 $n\ge2$ 及 $b>0$ 使
$$
       D(t_0+y)=b y^n+O(y^{n+1}).                                    \tag{1}
$$
确实，令 $f=\langle A\rangle,\ g=\langle B\rangle,\ \widehat g=\langle AB\rangle/\langle A\rangle$。有 $D(t_0)=D'(t_0)=0$。在 $g'(t_0)\ne0$ 时，[移动方程](ember.md)给 $g'<0$，[严格热导数](flume.md)给 $f'<0$，用到了删 $a$ 后另一端仍与 $b$ 连通。于是
$$
       D''(t_0)=(\log R)''(t_0)+2(\log f)'(t_0)(\log g)'(t_0)>0 .
$$
在 $g'(t_0)=0$ 时，按[导数为零的情形](ember.md#导数为零的情形)，有偶数 $n\ge2$ 使 $g-g(t_0)$ 到 $y^n$ 才有非零项，系数严格负，$\widehat g-\widehat g(t_0)$ 同阶系数非负，低阶也全为零。把
$$
            D=u_A(\widehat g/\widehat g(t_0)-1)
                               -u_1(g/g(t_0)-1)
$$
代入即得 (1)。此时 $u_B-u_1=O(y^n)$。

## 热段内插

记 $d=N-1,\lambda=l(l+d-1),\ v=2l+d-1$。短热段乘 $C$ 的第 $l$ 次球谐本征值相对于原段的比是
$$
       H_l(s)=e^{-s}\left(\cosh(vs)-\frac{d-1}{v}\sinh(vs)\right).
$$
事实上按[相邻次数](coil.md#一条短段)，它是 $\exp[(-1\pm v)s]$ 的组合，零阶值一，一阶导数 $-d$。故乘 $1+C$ 后把常数模归一，连同时间补偿相对于原热臂的本征值比是
$$
        Q_l(s)=e^{-cs^2\lambda}\,\frac{1+H_l(s)}{1+e^{-ds}} .
$$
$s^j$ 系数关于 $\lambda$ 为次数不超过 $\lfloor j/2\rfloor$ 的多项式，且 $s^{2k}\lambda^k$ 的系数为
$$
             a_k(c)=[z^k]e^{-cz}\cosh^2\sqrt z .                     \tag{2}
$$
这是因 $v^2=(d-1)^2+4\lambda$，在最高项只保留双曲余弦的一项。原热时间 $t_0>0$ 保证各次展开可在整图积分下进行。

以 $U_F(s)$ 记新配分除以 $Z_F(t_0)$。在每个 $s$ 次数内，将本征值比的 $\lambda^j$ 换为 $(-\partial_t)^j$ 作用于 $u_F(t_0)$。由 (1) 及 $n$ 偶得
$$
     U_{AB}+U_1-U_A-U_B=b n!\, a_n(c)s^{2n}+O(s^{2n+1}).             \tag{3}
$$
对 $n=2$ 取 $c=1$，则 $a_1=0,a_2=-1/6$，故 $U_A-U_1,U_B-U_1$ 各为 $O(s^3)$。对 $n>2$，有 $U_A-U_1=O(s^2), U_B-U_1=O(s^{2n})$。只要使 $a_n(c)<0$，由
$$
 U_{AB}U_1-U_AU_B
  =U_1(U_{AB}+U_1-U_A-U_B)-(U_A-U_1)(U_B-U_1)
$$
即得严格降低。

最后以 $e^{2xt-t^2}=\sum H_j(x)t^j/j!$ 定义此处的 Hermite 多项式。对偶 $n$，由 (2)
$$
         a_n(c)=\frac{c^n}{2n!}
             \left(1+\frac{H_{2n}(1/\sqrt c)}{H_{2n}(0)}\right).
$$
$H_{2n}(0)>0$，在正半轴第一个极小值为负，且绝对值严格大于零点处，见[振幅递增式](ember.md#导数为零的情形)。取 $1/\sqrt c$ 为该点即得所需负号。
