# 远半空间对真球内全部记录的平方散度严格幂

**条件定理，研究推导待复核。** 取三维最近邻临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。以 $A$ 表半径 $r\ge1$ 格盒中的任意一组原角，$X$ 为距其中心 $R\ge 16r$ 的完整坐标半空间内的真自旋。记两端真实边缘为 $\nu,\pi$，联合律为 $\mu$。令 $q$ 为取同心半径 $\lfloor R/4\rfloor$ 自由盒时的 $A$ 端边缘。取
$$
                b=1+2\epsilon>1,\qquad
              \delta=(r/R)^b ,
$$
其中 $\epsilon$ 为[小接线严格幂次](../smoothing/pin.md)的常数。则
$$
     \boxed{\qquad
       \int\left(\frac{d\mu}{d(\pi\otimes q)}-1\right)^2
                                d(\pi\otimes q)\le C\delta .
            \qquad}                                                 \tag{1}
$$
这里在 $A$ 端用一份大自由盒边缘，在半空间端用真实律。特别有**真边缘的互信息**及 Hellinger 距离平方界
$$
    D(\mu\Vert\pi\otimes\nu)+
         \int\frac{(k-1)^2}{k+1}\,d\pi\,d\nu\le C\delta,\qquad
                          k=d\mu/d(\pi\otimes\nu).                  \tag{2}
$$
(2) 对任一连续磁场极限中的同样记录成立，无需已知真磁场分隔。此处没有将 (1) 中的 $q$ 换成 $\nu$。

## 在独立反号后使用真实镜像

在远端边界整层作反射 $\theta$。对任一非负有界 $f=f(A)$，写 $h_f=E[f\mid X]$，$f_\pm=(f(A)\pm f(-A))/2$。按[完整整层 Markov 性](../../ising-ii/plane.md)，
$$
                       E h_{f_+}^2=E[f_+\theta f_+] .
$$
两份 $f_+$ 在各自盒的同时反号下不变。以两只上述大自由盒作邻域，用[各盒独立反号后的删边 (1)](sign.md#有限图)及小接线幂次，得到
$$
              E h_{f_+}^2\le \exp(C\delta)\left(\int f\,dq\right)^2. \tag{3}
$$
若 $R/r$ 为有界比例，固定比例的柱曲率及分片给同一形式，常数可增大。所有费用均取到大盒壁为止，没有在两端之间插入第三个几何平均尺度。

另一方面，给定 $X$ 后，将 $A$ 全部反号的密度比至多 $\exp(C\sqrt\delta)$，由[任意端角型的整圈振幅](orbit.md#两端的任意角型)及小接线幂次。具体可先在有限自由图给定远侧任意有限组角，曲率在加边及把远端扩大到整个远壳后只增，再取自由极限并用条件鞅收敛。故
$$
             |h_{f_-}|\le C\sqrt\delta\,h_{f_+}.
$$
全体自旋同时反号下两项正交，所以
$$
       E h_f^2\le (1+C\delta) E h_{f_+}^2
                  \le (1+C'\delta)\left(\int f\,dq\right)^2 .       \tag{4}
$$

取 $A$ 的任意有限分割 $(A_i)$。在 (4) 逐个用 $f=\mathbf1_{A_i}$，除以 $q(A_i)$ 后相加，右侧至多为 $1+C'\delta$。左侧恰为 $\mu$ 对 $\pi\otimes q$ 在这份分割及完整 $X$ 上的密度平方积分。取递增分割穷尽 $A$ 记录，即得 (1)。这个计算也给
$$
   \left\|\frac{d\mu}{d(\pi\otimes q)}(\cdot,y)\right\|_{L^2(\pi)}^2
                      \le 1+C'\delta\quad\text{对 }q\text{ 几乎所有 }y .
$$
确实对分割每格已有相同的逐格界，再用二阶收敛即可。

由相对熵链式等式，
$$
      D(\mu\Vert\pi\otimes\nu)
                   =D(\mu\Vert\pi\otimes q)-D(\nu\Vert q)
                   \le \log(1+C'\delta).
$$
使用 $(x-1)^2/(x+1)\le C(x\log x-x+1)$，得 (2)。取连续场极限时，先投影到固定个磁窗上的有限连续性分割，再由格点收敛传递和取上确界。允许任意私人随机处理，由条件 Jensen 或相对熵数据处理即得。球和半空间可在极限中作共同欧氏运动。

## 较低密度区

(2) 直接给出
$$
       (\pi\otimes\nu)\{k<1/2\}\le C(r/R)^b,\qquad
                  \int_{\{k>2\}} k\,d\pi\,d\nu\le C(r/R)^b.
$$
严格超过一次的幂还可结合[半轴传播](inverse.md)，在极限真磁记录上对相反方向的相对熵得到同阶上界。
