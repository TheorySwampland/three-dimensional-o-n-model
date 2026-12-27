# 直连桥上一份随点移动的末图响应等于空间占时

**研究推导，待复核。** 取[逐点终窗](valve.md#结论)及[同向双弱端的任意次标签](recycle.md#结论)的全部假设。三维零场最近邻球面，$N=3,4$，同温偶周期端点极限，W、真面幂次间隔、有效空带、宽二荷纪录和严格向外幂、[常数和终点壳](../rise/equal.md#结论)的外档条件，$d_s=b_s/g_s\to d>0$。在有效图 $q$ 用 $U,P,\mu,p,b,g,m,Q,q_0=1/\alpha,\alpha=1/\sqrt2$ 的同一单位，$\int L(dx)d\mu\to dx$。$p$ 是整条直连桥 $U\to P$ 的末图，包含切口以前和以后的扣量。

## 结论

令 $\varphi$ 为支在 $1<|x|<2$ 中的光滑非负概率密度，$\varphi_r(x)=r^{-3}\varphi(x/r)$。按[向内合格半径](../frame/fan.md#相隔很远的尺度)取 $r\downarrow0$。对 $x=i/s$，记
$$
    I_r=\int G\varphi_r,\qquad f_x^r(z)=\frac{\varphi_r(z-x)}{I_r},
    \qquad
    \gamma=\sqrt g\,c_3/c_2,\qquad
    R_r(E)=\frac1m\sum_{x\in E} T_i
                       \frac{V_p(i,f_x^r)}{\gamma}.
$$
$c_2=d/\sqrt2,\ c_3>0$ 是[微观荷系数](../blocktilt/floor.md#结论)。$V_p(i,f_x^r)$ 中窗按普通磁单位。对内紧盒 $K$ 上有界连续 $\chi$，
$$
 \boxed{\qquad
     \lim_{r\downarrow0}\limsup_s
        \int |R_r(\chi)-L(\chi)|^2\,d\mu=0 .
             \qquad}                                               \tag{1}
$$
$\chi$ 在盒外置零。先取固定的 $r$ 送格距至零。并无对路上某个单独格点的相对误差结论。

普通磁窗的能量在这里很小。确实 $I_r\asymp G(r)\to\infty$，$\sup G*\varphi_r\lesssim I_r$。每个固定 $r$，
$\sup_{x,y}|V_q(j,f_x^r)/\sqrt g-p_{f_x^r}(y)|\to0$，$p_f=G*f$，$y=j/s$ 在所用紧区。用[分离角词及窗](../frame/chamber.md#结论)，或用逐行平方误差先换回原核，再以 $C|x-y|^{-\rho}$ 的可积性去近区。两窗二点同样。因此
$$
   p_{f_x^r}(x)=1,\qquad
   \sup_{x,y}p_{f_x^r}(y)\lesssim1,\qquad
       \sup_{x,y}G(f_x^r,f_y^r)\lesssim I_r^{-1}.                   \tag{2}
$$
再用 $m_s$ 的强一次收敛到常数得[逐点终窗 (2)](valve.md#结论)可用，常数与 $r$ 无关。因而 $R_r$ 的同高二阶质量一致消失，$L$ 的同式由[局部高矩](layerspread.md#任意集合与任意层)同样得到，交叉式用 Cauchy。

## 两种次数和一根额外腿

先在法向间距至少 $\delta$ 的 $x,y$ 上作格胞密度比较，写 $k=G(x-y)$。$\simeq$ 表位置乘积测度下的一次绝对误差趋零。对 $f=f_x^r$ 有
$$
 \begin{aligned}
          \int \frac{T_iT_j}{b^2}d\mu
                        &\simeq 2\alpha k,\\
          \int \frac{T_iT_j V_p(i,f)}{b^2\gamma}d\mu
                        &\simeq 2\alpha k\,p_f(x).
 \end{aligned}                                                     \tag{3}
$$
首式甚至可不要求 $d>0$，直接用[真一、二荷版](concert.md#结论)。给两根弱端同一未来零方向 $a$，$i,j$ 两点分别给 $b_0,c$，两两 Lorentz 内积取一。按[三色记号](../rise/gram.md#三维的颜色空间)用 $\sqrt2$ 倍实自旋，使一对的费用为负内积乘 $V$。每处两腿时只有两根外腿各接一处，其余 $ij$ 一条边。读任一外腿指定接法，两次停留按一种次序取值。二者合计才是 $T_iT_j$。按[真实切口](../traceaxis/active.md#普通链的绝对时间)每种次序的编号数都是四。参考中每种次序为 $q_0 c_2^2 g^2 k$，故除以 $b^2$ 得首式。

次式把 $i$ 的次数加至三，再给 $f$ 一根与 $a,c$ 正交、同 $b_0$ 内积为一的实三列。普通腿只能接 $i$。按[三荷版 (1)](recycle.md#结论)取系数，每份原来的接法只把 $c_2$ 改为 $c_3$ 并多 $\sqrt g\,p_f(x)$，编号数在等式两边同时乘三。得到 (3)。同法只留 $i$ 一处也有
$$
             \int T_i V_p(i,f)/(b\gamma)\,d\mu\simeq p_f(x).
                                                                  \tag{4}
$$

## 两根额外腿只需逆向的非负项

令 $l=f_y^r$。在 $p$ 上用 $\Pi_p((i,f),(j,l))$ 表两条普通桥的指定配对质量，四根腿的空间单位不变。写
$$
 \begin{aligned}
  B_{12}&=\int\frac{T_iT_j}{b^2\gamma^2}
                    \Pi_p((i,f),(j,l))\,d\mu ,\\
  B_{21}&=\int\frac{T_iT_j}{b^2\gamma^2}
                    \Pi_p((i,l),(j,f))\,d\mu ,\\
  B_*&=\int\frac{T_iT_j}{b^2\gamma^2}
                    \Pi_p((i,j),(f,l))\,d\mu .
 \end{aligned}
$$
三项非负。同样以上标 $\circ$ 记参考值，
$$
       (B_{12}^\circ,B_{21}^\circ,B_*^\circ)
         =2\alpha k\big(p_f(x)p_l(y),\
                  p_l(x)p_f(y),\ kG(f,l)\big).
$$
则有
$$
     B_{12}+\tfrac14 B_*\simeq B_{12}^\circ+\tfrac14B_*^\circ,
       \qquad
     B_{21}+\tfrac14 B_*\simeq B_{21}^\circ+\tfrac14B_*^\circ .
                                                                  \tag{5}
$$
确实以 $a,a,b_0^3,c^3$ 和两根普通终窗 $f,l$ 读[双弱端磁表](recycle.md#结论)。两窗取独立方向 $u,v$，各自的三个坐标为同 $a,b_0,c$ 的内积，记为 $u_1,u_2,u_3$ 等。整体有五对，去掉公共负号。令两窗各接一处不同真点，$u_2v_3$ 的系数在 $b^2\gamma^2$ 单位是 $36 B_{12}$，因为每种次序各有 $(3!)^2$ 份编号。反过来得到 $36 B_{21}$。若两窗互配则 $[u,v]$ 的系数为 $18 B_*$，因为 $i,j$ 之间两边的编号须除以二。当两窗有一根接外端或同时接同一处时，只会产生其它单项式。按[三阶 Gram 阵的逆](../rise/gram.md#三维的颜色空间)，$[u,v]$ 中 $u_2v_3,u_3v_2$ 的系数分别为 $1/2$。取这两项系数即得 (5)，其中 $18/(2\cdot36)=1/4$。这是两根普通窗分别取方向的计算，不必证明 $B_*$ 单独有真空极限。

说明 (3)–(5) 的切口量如何取一次绝对误差。固定 $r,\delta$，在真点及自由磁槽先用[双槽磁表](concert.md#结论)的截断。光滑窗只留与两标记都有正法向间隙的部分，允许依 $i,j$ 改变。每份被抽出的实际配法在该分离区至多为 $C_{r,\delta}(1+m_s(i)+m_s(j))$，由[树上估计 (5)](valve.md#两根同向弱端放入树界)直接对两枚标记应用；该证明已在指定配法上操作，只有某个标记没有额外末图腿时在该处用两腿，$u=\sqrt g$ 即可。故真点截断可以撤去，依测度误差给一次绝对误差。普通窗删去的部分 $f'$ 有
$$
       \sup_j V_q(j,f')/\sqrt g+\int f'(1+m_s)d\ell+V_q(f',f')^{1/2}
                            \longrightarrow0
$$
于先送格距、后撤限的次序。第一项用磁行平方误差和可积幂，余项用边缘的一致可积性及一致有界的窗密度。把这枚删去的腿单独除以上述小量再用树界，就可按同一次序复原原窗。所有估计对固定 $r$ 的移动窗一致。

在 $p$ 上按[实轴比较](valve.md#两根同向弱端放入树界)，有
$$
    V_p(i,f)V_p(j,l)
             \le\langle X_i X_j X(f)X(l)\rangle_p.
$$
右侧恰为三份指定配对之和。由 (5) 次式和 $B_{21}\ge0$，$B_*\le B_*^\circ+4B_{21}^\circ+o_{L^1}(1)$。所以
$$
  \int\frac{T_iT_j V_p(i,f)V_p(j,l)}{b^2\gamma^2}d\mu
       \le B_{12}^\circ+3B_{21}^\circ+B_*^\circ+o_{L^1}(1).
                                                                  \tag{6}
$$
在固定法向间隙下，(2) 使后两项在 $r\downarrow0$ 时一致趋零。首项正是 $2\alpha k$。反向配对的非负性在这里用来控制余下那份 $B_*$，不需要将两根真实臂换成乘积。

对 (6) 乘 $\chi(x)\chi(y)$，先取 $\chi\ge0$，在所限间隙上求和。再用 (3) 计算交叉项及原时间平方。先送格距，再送 $r\downarrow0$，最后用[逐点终窗 (4)](valve.md#结论)的同高控制令间隙趋零，得到 (1)。有号测试分正负即可。
