# 整个有限径向带的半周期及同心环的标量轴

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$ 的任一伸缩不动磁聚点。沿用[相反两侧的实闭包与半个模周期](cocycle.md#半个模周期)。将该处的常数项与整条正欧氏时间轴相比较。这里允许使用两份有限带制备逼近，在模带的边缘以另一只盘控制误差。

## 有限带与结论

写 $M=M_1$、$\Delta=\Delta_M$、$J=J_M$，$B=-(2\pi)^{-1}\log\Delta$，$D$ 为[完整物理径向能量](../fixed/group.md)，$E_L=\mathbf1_{[0,L]}(D)$。长度乘 $r$ 的酉为 $L_r$。取
$$
   G_h=G(M_{e^{-h}}:M_{e^h}'),\qquad
       b_{h,v}(z)=\langle G_h,\Delta^{iz}v\rangle,\qquad
       v\in E_L\mathcal K,\quad \|v\|\le1 .
$$
设 $0<\epsilon<1/2$。上式在 $|\Im z|<1/4$ 定义，按[盘模的解析宽度](../copy/frame.md#伸缩和盘模的解析宽度)。对任一固定 $T<\infty$，有延拓到 $|\Re z|\le T,\ |\Im z|\le1/4$ 的连续值，且
$$
   \boxed{\qquad
      \sup_{|\Re z|\le T,\ |\Im z|\le1/4}
              |b_{h,v}(z)-\langle G_h,v\rangle|
                              \le C_{L,T,\epsilon}h^{1/2-\epsilon}.
           \qquad}                                                  \tag{1}
$$
$h$ 充分小，常数对全部这些场一致。特别，对任何固定正整数 $j$，
$$
       \sup_{v\in E_L\mathcal K,\ \|v\|\le1}
                    |\langle G_h,B^j v\rangle|
                              \le C_{L,j,\epsilon}h^{1/2-\epsilon}
$$
由 Cauchy 公式即得。这里只在有限带向量上作用 $B^j$。

若 $v$ 是能量 $d>0$ 的单位标量初级，置
$$
          \Psi_v(u,0)=(2u)^{-d}L_u v,\qquad
       \lambda_h(v)= e^{hd}
        \langle \Delta_{M}^{1/4}L_{e^{-h}}G_h,v\rangle .
$$
$\lambda_h(v)$ 正是[一份整外部普通互信息的无穷远标量](../selection/dual.md#结论)，$R=e^h$ 时从内侧取外包盘，也可先稍微增大 $R$。有
$$
 \boxed{\quad
      \sup_{u>0}
        \left|(1+u^2)^d\langle G_h,\Psi_v(u,0)\rangle
                                           -\lambda_h(v)\right|
                            \le C_{d,\epsilon} h^{1/2-\epsilon}.
         \quad}                                                     \tag{2}
$$
未预先要求 $G_h$ 的标量投影有极限。特别在 $d>2$ 时，$\lambda_h(v)$ 等于
$$
         2\cosh(dh)s_v(D_1)
               - s_v(\{e^{-h}<|x|<e^h\})
$$
由[两份补片 (1)](../selection/dual.md#结论)。这里单片的物理读数由重叠窗口定义。

## 固定一只低带制备

先取 $D v=d v$，允许零能量。给任意固定 $N>L$，由[完整物理带的右逆 (1)](../copy/frame.md#结论)选取 $X\in M_{1/4}$，满足
$$
             \|X\|\le C_N,\qquad E_N\Delta^{1/4}X\Omega=v .
$$
写 $X_r=r^{-d} L_r X L_r^*$，$0<r<1$。对固定 $R\in[1/2,1]$，由[小盘的热缩放 (5)](../copy/frame.md#较小的盘)，
$$
     \Delta_{M_R}^{1/4} X_r\Omega
                   =R^{-d}L_R v+O_N(r^{N-d}).
                                                                    \tag{3}
$$
确实缩回 $R$ 的读数等于 $r^{-d}(r/R)^D\Delta^{1/4} X\Omega$，这里取 $r<R$。对 $X_r^*$ 的同式把 $v$ 换成 $Jv$，因 $J\Delta^{1/4}X\Omega=\Delta^{1/4}X^*\Omega$ 且 $J$ 保持径向能带。若 $v$ 为任意 $E_L$ 中向量，可用同一列估计。具体把 $v$ 换成 $r^{-D}v$ 取一次线性右逆，再按 $r$ 缩放而不另乘因子，(3) 右边主项改为 $L_R R^{-D}v$，余项 $O_N(r^{N-L})$，算子范数至多 $C_N r^{-L}$。这样不需逐场计数低带的不同本征值。

以 $C_{h,r}(z)=\langle G_h,\Delta^{iz+1/4} X_r\Omega\rangle$。先将 $X_r$ 分成自伴两部。每一部的模带在两侧分别取 $X_r\Omega$ 和其 $J$ 像的模时间平移。它们在 $|\Re z|\le(2\pi)^{-1}\log(1/h)-C$ 上的配对均为实数且相同，由[两边实闭包及反演 (8)](cocycle.md#相反两侧的实闭包)即可。因此两部都可用周期 $i/2$ 延拓。与该处的 Laurent 估计完全一样，给任意 $0<\epsilon_0<1/2$ 有
$$
      \sup_{|\Re z|\le T,\ |\Im z|\le1/4}
           |C_{h,r}(z)-C_{h,r}(0)|
                    \le C_{N,T,\epsilon_0}h^{1/2-\epsilon_0}r^{-L}.
                                                                    \tag{4}
$$

## 在闭带的两边消除制备误差

取 $r/2\le r'\le r$，令 $Y=X_r-X_{r'}$。即使 $Y\Omega$ 自身的范数很大，在 $|\Re z|\le T$ 的两条边，仍有
$$
            |C_{h,r}(z)-C_{h,r'}(z)|
                        \le C_N\|G_h\|r^{N-L}.                     \tag{5}
$$
先看上边 $z=s+i/4$。对 $|s|\le T+2$，$\Delta^{is} M_{1/2}\Delta^{-is}$ 在 $M_{e^{-h}}$ 内，因原盘有固定余量，见[半径余量 (4)](cocycle.md#两份真实边界)。又 $G_h$ 在 $M_{e^{-h}}'$ 的自伴真空实闭包中，故
$$
 \begin{aligned}
       |\langle G_h,\Delta^{is}Y\Omega\rangle|
          &\le\|G_h\|\,\|\Delta_{M_{e^{-h}}}^{1/4}
                                                  \Delta^{is}Y\Omega\|\\
          &\le\|G_h\|\,\|\Delta_{M_{1/2}}^{1/4}Y\Omega\|.
 \end{aligned}
$$
首行用 $\|\Delta_{M_{e^{-h}}}^{-1/4}G_h\|\le\|G_h\|$。第二行用[Tomita 图包含给出的平方根形式序](../membrane/quarter.md#只向一侧留下小片)。按 (3) 最后一个向量的范数至多 $C_N r^{N-L}$。下边先用 $J G_h=G_h$ 换成 $Y^*$ 的上边，再用 (3) 即得。

在上述略宽矩形的竖边上用 $C_N\|G_h\| r^{-L}$，这是闭带上的一般谱上盖。在小矩形 $|\Re z|\le T$ 内，两条水平边合起来的调和测度有共同正下界 $\alpha$。用两常数定理，或先在每个实部周围取半宽为一的小矩形，就有
$$
       |C_{h,r}(z)-C_{h,r'}(z)|
                    \le C_N\|G_h\| r^{\alpha N-L}
               \qquad(|\Re z|\le T,\ |\Im z|\le1/4).
$$
选 $N$ 使 $\alpha N>L$，对二进 $r$ 求和。中心线上按 (3) 极限恰为 $b_{h,v}$，故解析唯一性及闭带一致收敛给
$$
        |C_{h,r}(z)-b_{h,v}(z)|
                    \le C_N\|G_h\| r^{\alpha N-L}
$$
在该闭带成立，边界按连续值。这里没有把 $v$ 假定为 $\Delta^{\pm1/4}$ 的定义域向量。

令 $\epsilon_0=\epsilon/2$，选小正数 $\gamma$ 使 $\gamma L<\epsilon/2$，并取 $r=h^\gamma$。最后增大 $N$ 使 $\gamma(\alpha N-L)>3$。由[梯度范数 (7)](cocycle.md#互信息梯度的上界)及 (4)，得到 (1)。

## 两个端点及标量的正时间轴

在 $z=-i/4$，
$$
 \begin{aligned}
 C_{h,r}(-i/4)
      &=\langle G_h,J X_r^*\Omega\rangle\\
      &=\langle \Delta_{M_{e^h}}^{1/4}G_h,\,
                     J\Delta_{M_{e^{-h}}}^{1/4} X_r^*\Omega\rangle .
 \end{aligned}
$$
后一等式因 $J M_{e^{-h}} J=M_{e^h}'$。用 $J L_a J=L_{1/a}$ 和 (3)，得
$$
         b_{h,v}(-i/4)=
           \langle \Delta_{M}^{1/4}L_{e^{-h}}G_h,e^{hD}v\rangle .
$$
对纯能量 $d$ 的标量初级这就是 $\lambda_h(v)$。取 $z=i/4$ 时同值，由 (4) 前的周期及闭带极限。

最后取 $z=i\beta$，$-1/4<\beta<1/4$。对于标量初级，盘模作用的时间轴分式给
$$
        \Delta^{iz}v=(1+u^2)^d\Psi_v(u,0),\qquad
          u=\frac{1-\tan(\pi\beta)}{1+\tan(\pi\beta)}.
$$
说明分式与号。取 $v=2^d\Psi_v(1,0)$，沿实时间用 $w$ 为复坐标，正虚轴为正热隙。对实 $z$，$\Delta^{iz}=e^{-2\pi iz B}$ 在轴上把 $w$ 送到
$(w-\tanh(\pi z))/(1-w\tanh(\pi z))$。用[标量点协变及上半平面延拓](../membrane/mark.md#标记真正落到哪里)在 $w=i$ 处取导数倍率的 $d$ 次幂。再沿 $z$ 延至所取的虚轴，由带解析性，像仍在上半平面。此时 $w=i$ 的像为 $iu$，导数倍率为 $(1+u^2)/2$，给上式。$u$ 遍历全正轴，(1) 在闭带上成立，故得所述统一的 (2)。本页并未由此控制单独的薄环单片项。
