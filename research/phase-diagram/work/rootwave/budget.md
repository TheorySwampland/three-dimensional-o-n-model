# 冻结平面外记录后降场的横谱与角相对熵

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，逆温在有序集内紧区间。在偶周期立方盒上用 $\nu_h$ 表示实场 $hX$ 的律，取横轴 $Y$，用 $\lambda_h$ 表示全图平面外坐标 $z$ 的边缘，$V$ 为体积。给定 $z$ 后，平面角服从耦合 $\beta r_i r_j$、场强 $h r_i$ 的 XY 律，$r_i=\sqrt{1-|z_i|^2}$。记 $\nu_t^z$ 为保持记录不动、只把条件角图的场改成 $t r_i$ 的律。条件读数 $X_i,Y_i$ 均含半径因子。以下 $\mathsf D$ 为相对熵，
$$
    m=m_*(\beta),\qquad \rho=\rho_*(\beta),\qquad
       \lambda=m/\rho,\qquad A=m^2/\rho,\qquad R=h^{-1/2}.
$$

## 结论

对每个 $\epsilon>0$，有
$$
 \boxed{\begin{aligned}
   \liminf_{V\to\infty}
       \frac{\mathbb E_{\lambda_h}\mathsf D(\nu_h^z\Vert\nu_0^z)}V
       &\ge \frac{\lambda^{3/2}}{24\pi}h^{3/2}
                                  -C_\epsilon h^{13/8-\epsilon},\\
   \limsup_{V\to\infty}\frac{\mathsf D(\lambda_h\Vert\lambda_0)}V
       &\le \frac{(N-2)\lambda^{3/2}}{24\pi}h^{3/2}
                                  +C_\epsilon h^{13/8-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
即使先抽取外场 $h$ 下的全张记录，条件角相对熵仍至少要支付一根横轴的首项。若只保留半径表，第二行的相对熵不变，因为两种边缘的密度比只依赖半径。

记 $M_t^z(i)=\nu_t^z X_i$，
$$
   T_t^z(i,j)=\nu_t^z(Y_iY_j),\qquad
   C_t^z(i,j)=\operatorname{Cov}_{\nu_t^z}(X_i,X_j).
$$
用横线表示按 $\lambda_h$ 平均，与 $t$ 无关。平均后各量平移不变，用下标 $h$ 而不带横线或上标的量表示真实场 $h$ 的同一读数。取 $t=a h$，$0<a\le1$。有如下有限盒式，对每一格频率 $k$ 成立，
$$
 \boxed{\qquad
   \widehat{\bar T}_t(k)\ge
      \frac{M_h\widehat T_h(k)}{M_h-(h-t)\widehat T_h(k)}
               -\frac{M_h-\bar M_t}{t}.
       \qquad}                                                      \tag{2}
$$
这里 $\bar M_t=\mathbb E_{\lambda_h}M_t^z(0)$。在 $a$ 固定、$R k\to p$ 的体极限及小场极限中，(2) 给 $h\widehat{\bar T}_t(k)$ 的下极限至少为 $A/(|p|^2+a\lambda)$。特别注意这里改变条件角图的场，记录仍在强场 $h$ 抽取。

## 两套场腿的独立角速度

在条件圆周上保留第一套 $t r_i$ 场腿，增加第二套 $(h-t)r_i$ 场腿。给第一套相位速度 $f_i$，第二套相位速度 $b f_i$，$b$ 为任意实数。两个标签在零相位均沿 $X$。由[圆周相位的二次型单调性 (2)、(3)](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，增加第二套腿不会降低相位曲率。按 $\lambda_h$ 平均，把格频 $k$ 的正余弦两个测试相加后除以体积，得
$$
    t\bar M_t-t^2\widehat{\bar T}_t(k)
       \le [t+(h-t)b^2]M_h-[t+(h-t)b]^2\widehat T_h(k).
$$
右端的横核是实际的 $T_h$，因给定记录后 $Y$ 反号对称。由 Ward 和非负性，$0\le\widehat T_h(k)\le M_h/h$。取
$$
                  b=\frac{t\widehat T_h(k)}
                              {M_h-(h-t)\widehat T_h(k)}
$$
即为 (2)。这一步对任意温度成立。

按[条件 XY 的纵横比较及两终点 (1)、(3)](../../../ising-to-o-n/work/lee/partner.md#两次独立配对)，乘回半径有
$$
   0\le C_t^z(i,j)\le T_t^z(i,j),\qquad
      T_t^z(i,j)^2\le C_t^z(i,j)
                  [C_t^z(i,j)+2M_t^z(i)M_t^z(j)] .                  \tag{3}
$$
从而 $M_t^z(i)$ 随 $t$ 不减。写 $\bar L_t=\sum_j\bar C_t(0,j)$，则 $d\bar M_t/dt=\bar L_t$。熵的链式分解给
$$
 \int_0^h t\bar L_t\,dt
   =\frac{\mathbb E_{\lambda_h}\mathsf D(\nu_h^z\Vert\nu_0^z)}V
   =\frac{\mathsf D(\nu_h\Vert\nu_0)-\mathsf D(\lambda_h\Vert\lambda_0)}V.
                                                                    \tag{4}
$$
由[实际齐次正场展开 (1)、(2)](../thermal/correction.md#结论)，
$$
   \lim_{V\to\infty} \mathsf D(\nu_h\Vert\nu_0)/V
     =hM(h)-P(h)
     =\frac{(N-1)\lambda^{3/2}}{24\pi}h^{3/2}
                        +O_\epsilon(h^{13/8-\epsilon}),
                                                                    \tag{5}
$$
其中 $M(h)$ 为体磁化，$P(h)$ 为体增压。于是
$$
    0\le M_h-\bar M_t
            \le \mathsf D(\nu_h\Vert\nu_0)/(Vt)
            \le C/(aR)
                                                                    \tag{6}
$$
在固定小 $h$、体积充分大后成立。

## 低频测试

取 $D=R^{1/4}$，$R^{-1/4}\le a\le1$。实际横谱用[增宽频带 (3)](../thermal/correction.md#一条频率较大的腿)的二阶情形，在 $p=R k$，$|p|\le D$ 时有
$$
    h\widehat T_h(k)=\frac{A}{|p|^2+\lambda}
                       +O(R^{-1+1/16}),\qquad M_h=m+O(R^{-1}).
$$
先固定 $h$ 后可取充分大的周期盒使同一估计在全部格频上成立，因固定场时局部收敛加[统一指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)给出 Fourier 核的一致收敛。在 $0\le y\le M$，$M$ 一致离开零时，$My/[M-(1-a)y]$ 的两偏导都至多 $C/a^2$。由 (2)、(6)，在同样的频带上有
$$
  h\widehat{\bar T}_t(k)\ge
         \frac{A}{|p|^2+a\lambda}-C R^{-1+1/16}a^{-2}.               \tag{7}
$$

取实测试 $f$，以不带体积因子的 Fourier 求和记
$$
 \widehat f(k)=R^3 F_a(R k),\qquad
        F_a(p)=\frac{A\,\mathbf1_{\{|p|\le D\}}}{|p|^2+a\lambda},
 \qquad
        I_a=\int F_a(p)^2\frac{d^3p}{(2\pi)^3}
               =\frac{A^2}{8\pi\sqrt{a\lambda}}+O(D^{-1}).
$$
因 $F_a$ 的积分至多 $CD$，(7) 与 Riemann 和给
$$
 \liminf_{V\to\infty}R^{-2}\sum_j f(j)\bar T_t(0,j)
                  \ge I_a-C D R^{-1+1/16}a^{-2}.
$$
第二项在所取范围为 $O(R^{-3/16})$。另有
$\limsup\|f\|_\infty\le C D$，
$\lim R^{-3}\sum_j f(j)^2=I_a$。

用 (3) 时同时对记录和位置作 Cauchy，
$$
 \left|\sum_j f(j)\bar T_t(0,j)\right|^2
    \le\bar L_t\sum_j f(j)^2
       [\bar C_t(0,j)+2\mathbb E_{\lambda_h} M_t^z(0)M_t^z(j)] .
$$
方括号内的第二项可由 $2\nu_h(X_0 X_j)$ 放大，先逐表加强到 $h$，再用 (3) 中的纵向正关联。对实际场，由[同号两腿比较](window.md#同号两腿限制小体积)有 $\nu_h(X_0 X_j)\le M_h^2+T_h(0,j)$。又有
$\sum_j\bar C_t(0,j)\le\bar M_t/t\le1/t$。所以右边的加权和除以 $R^3$ 后，上极限至多
$$
              2m^2 I_a+C[I_a/R+D^2/(aR)] .
$$
两边合并，得
$$
 \liminf_{V\to\infty} \frac{\bar L_{a h}}R
     \ge \frac{\lambda^{3/2}}{16\pi\sqrt a}
        -C\left[D^{-1}+\frac{I_a}R+
                      \frac{D^2}{aR}+D R^{-1+1/16}a^{-2}\right].
                                                                    \tag{8}
$$
这里用 $A^2/(m^2\sqrt\lambda)=\lambda^{3/2}$。对 $a\,da$ 积分，括号的总代价至多 $C R^{-1/4}$。首项在所略过的 $0<a<R^{-1/4}$ 上也只损失 $O(R^{-3/8})$。故在 (4) 用 Fatou 及 $\bar L_t\ge0$，得到 (1) 首行。与 (5) 相减得次行。

## 无场化学势的试验记录

对给定 $z$ 的零实场圆周图，沿第一格轴加 $X,Y$ 平面的化学势 $\mu$，令 $K_z(0)$ 为总时间角流的零偏移方差。用[条件圆周的二次下界](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)及相对熵变分，在 (1) 的试验记录下有
$$
   g(\mu)\ge
        \frac{\mu^2}2\limsup_{V\to\infty}
                  \frac{\mathbb E_{\lambda_h}K_z(0)}V
        -\frac{(N-2)\lambda^{3/2}}{24\pi}h^{3/2}
        -C_\epsilon h^{13/8-\epsilon}.
$$
取 $h=\mu^2/\lambda$，若能将右侧的方差下估为
$\rho+(N-2)\sqrt{\lambda h}/(4\pi)+o(\sqrt h)$，就能给 $g(\mu)-\rho\mu^2/2$ 的三次下极限系数 $(N-2)/(12\pi)$。保留条件实场 $h$ 时，[该方差的实际平均](power.md#结论)确有这个展开。**单纯撤去条件场只有相反方向的比较**，(2) 本身还未给出所需下界。
