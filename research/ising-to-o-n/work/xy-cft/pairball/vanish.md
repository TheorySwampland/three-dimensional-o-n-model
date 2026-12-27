# 正调和余量在大球上必须全部逃逸

**研究推导，待复核。** 取[子球共同入口律](affine.md)的条件 (1)，特别 $h$ 热调和、平移不变、非负且 $\langle v,h\rangle=1$。这里 $d=3$，$d\mu=v^2dq$。写 $h_a=a^{-3}L_{1/a}h,\ \xi_a=64C_1h_a,\ F_a=\xi_a/v$。在此只需对 $h$ 本身有有限的正底矩。没有假设真壁端值 $c$ 为零，也没有假设[真实截幅的倒数矩](../fixed/profile.md)在正底权下可积。

## 归一密度的逃逸

对任何满足上述条件的 $h$ 均有
$$
 \boxed{\qquad
   \lim_{a\to\infty}\int(F_a\wedge1)\,d\mu=0,\qquad
   \lim_{a\to\infty}\int F_a^p\,d\mu=0
                                      \quad(0<p<1).
       \qquad}                                                      \tag{1}
$$
特别 $F_a\to0$ 依 $\mu$ 概率，但每份密度的积分为一。这不同于只对固定真格读数以其自身的 $c=0$ 及截幅推出相同方向的上界。甚至对[任意固定光滑尺度平均](affine.md#用正底权变换)仍有 (1)。

写 $P_s f=e^{3s}v^{-1}e^{-sD}(vf)$。这是 $\mu$ 上保常数的正自伴半群，且在二阶均值零部分的范数不超过 $e^{-\gamma s}$，$\gamma>0$ 用正底层的谱隙。由[同心球公式 (4)](affine.md#用正底权变换)，
$$
                   P_s F_b=F_{b e^{-s}}\quad(s>0).
$$
于是 $m(a)=\int(F_a\wedge1)\,d\mu$ 随 $a$ 不增。正核的保常数性给
$$
 \begin{aligned}
     F_a\wedge1&\ge P_{\log(b/a)}(F_b\wedge1),\\
     \big\|(m(b)-F_a)_+\big\|_{L^2(\mu)}
                            &\le (a/b)^\gamma\sqrt{m(b)}
                                     \qquad(b>a).
 \end{aligned}                                                      \tag{2}
$$
第二行因 $(F_b\wedge1)^2\le F_b\wedge1$。送 $b\to\infty$，得对每个 $a>0$，
$$
               F_a\ge m_*:=\lim_{b\to\infty}m(b)
                                        \quad\mu\text{ 几乎处处}.
$$

现在解除反演后的热步。伸缩换元给 $C_1 L_{1/a}=L_{1/a} C_{1/a}$，故按非负单调极限
$$
         C_{1/a}h=\frac{a^3}{64}L_a \xi_a
                         \ \ge\ \frac{m_* a^3}{64} L_a v .         \tag{3}
$$
左边乘 $v$ 后在 $L^1(q)$ 中趋于 $v h$。确实按[单轴有限运动 (3)–(4)](radial.md#只沿时间轴的有限变换)在正底初级上的公式，
$$
             \langle v,C_b h\rangle
               =8(1+b)^{-6}
                      \langle\psi_{(1/(1+b),0)},h\rangle
               =(1+b)^{-6}.
$$
先用 $h^{(n)}=h\wedge n v$，二阶强连续性给 $v C_b h^{(n)}\to v h^{(n)}$ 于一阶。对余项用非负性和刚算出的总质量，先让 $b\downarrow0$ 后令 $n\uparrow\infty$ 即得。

而 (3) 的右边乘 $v\,dq$ 正是
$$
          m_*\left(\frac a{1+a}\right)^6 d\mathbb P_a,\qquad
          d\mathbb P_a=(1+a)^6\psi_{(1,0)}\psi_{(a,0)}dq .
$$
由[两窗分离 (1)–(2)](../pulse/separate.md#结论)，存在只读实际磁迹的事件 $D_a$ 满足
$$
           \mathbb P_a(D_a)\to1,\qquad
                       \int_{D_a} v h\,dq \to0 .
$$
后一式只需将该文的强算子极限用于 $\sqrt{vh}\in\mathcal K_\beta$。以 $D_a$ 测 (3) 即得 $m_*=0$。对 $0<p<1$，低于一的部分积分以 $m(a)^p$ 上盖，高于一的部分用 Hölder 和 $\int F_a\,d\mu=1$，至多为 $m(a)^{1-p}$。这证明 (1)。

## 用无穷测度或移动的正底权

令 $u=v/W$，$d\rho=W^2dq$，$p_a=\xi_a/W$。则在[子球式 (2)](affine.md#结论)里的概率对任何固定正规角概率均渐近奇异，
$$
        p_a\,d\rho\ \perp_{\rm as}\ \nu,\qquad
        p_a u_z\,d\rho\ \perp_{\rm as}\ \nu
                          \quad(z\text{ 为任一固定球内点}).       \tag{4}
$$
这里符号表示两概率的重叠总量趋零，$\nu\ll q$。确实两个概率关于 $\mu$ 的密度分别为 $F_a/u$ 和 $F_a u_z/u$，均依 $\mu$ 概率趋零，由严格正底性及上盖 $\nu$ 对应的一阶密度可得 (4)。同理 $p_a\,d\rho$ 在固定有限 $\rho$ 测度集上的质量未必消失，但它在那里相对任意**固定**一阶密度的重叠趋零。

撤掉 $C_1$ 后仍有
$$
         \boxed{\quad
                  \int ((h_a/v)\wedge1)\,d\mu\longrightarrow0 .
               \quad}                                               \tag{5}
$$
写 $k_a=h_a\wedge v$。$0\le C_1k_a\le C_1v$ 且 $C_1 k_a\le\xi_a/64$，由 (1) 及二阶支配得 $\|C_1 k_a\|_2\to0$。$k_a$ 有共同二阶上界，$C_1$ 单射，所以 $k_a$ 弱趋零，与 $v$ 配对即得 (5)。这一步适用于任何固定的非负尺度平均后得到的 $h$，未将依概率收敛传入连续平均。

当 $a\to\infty$ 时若 $h_a=h$ 沿任一子列成立，或 $v h_a\,dq$ 相对一份固定正规概率有统一的非零重叠，(5) 就给矛盾。另有相反方向，$a\downarrow0$ 时 $F_a\to1$ 于 $L^1(\mu)$，见[底态变换](affine.md#用正底权变换)。因此若有满足 (1) 之前假设的 $h$，中间必有从常数向失去全部重叠的转变。本文没有排除这种正入口律。
