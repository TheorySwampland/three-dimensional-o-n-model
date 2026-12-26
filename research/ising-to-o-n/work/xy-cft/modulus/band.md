# 只检验常数项的严格低谱带

**条件定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 取 [W](../normalization.md)。用[光向复制](../copy/pair.md)、[平滑后传递](../copy/window.md)及[开形状检验](../copy/shape.md)。下文加强该检验，只问 $C$ 的低谱带上 $B$ 的压缩。没有假定 $B$ 是算子，亦不要求柱曲率、正场或外整锥的标准部分占满。

## 判据

用[正半径算子笔](../modular/pencil.md)，令
$$
        E_T=\mathbf1_{[0,T^2]}(C),\qquad T\ge1.
$$
取一个实光滑形状乘子 $F$，在形状空间 $\Sigma$ 的某一非空相对开集上恒为一。可取 $F=1$。按[形状的域保持](resolution.md#乘子的一阶界)，$F$ 在 $\mathcal D=\operatorname{Dom}C^{1/2}$ 图范数有界。设
$$
      b_F^{\rm sp}(T)=\sup_{v=E_Tv,\ \|v\|\le1}|B[Fv]| .
$$
则
$$
       \boxed{\qquad
           \liminf_{T\to\infty}\frac{b_F^{\rm sp}(T)}{T}=0
              \quad\Longrightarrow\quad
                  B=0\quad\Longrightarrow\quad\text{全阶磁共形}.
             \qquad}                                               \tag{1}
$$
$E_T$ 只在施加形状乘子之前出现。尤其 $F=1$ 时只问严格低谱带的有限算子范数，和允许全部 $C[v]\le T^2$ 的单位向量不同，后者可以在任意高的谱上留小部分范数。

## 从真实能量作用控制高谱尾

记 $p=P_v,\ k=P_y,\ H=P_u,\ Q=P_{y^2}$，$R=\widehat R$，$G_t=e^{itD}$ 为保持 $p$ 的物理伸缩。取一份[联合读数的开盒](../copy/shape.md#找一份有正半径的状态)，使其中 $p,R$ 有固定的正上下界，横向均值 $Y$ 有界，$F=1$。可取更小内盒仍有非零谱投影。以下常数只依赖这个盒及 $F$。

对任意支在该盒内的单位向量 $\xi\in\operatorname{Dom}H\cap\operatorname{Dom}D$，在 $dm=dp/p\,dY\,dx,\ x=\log R$ 表示上有
$$
       \boxed{\quad
   \left(\int C[(1-E_T)\xi(p,Y,x)]\,dm\right)^{1/2}
        \le K\left(1+\frac{\|H\xi\|}T+\|D\xi\|+\|k\xi\|\right).
            \quad}                                                 \tag{2}
$$
这里右端使用 $H$ 的算子域，但没有要求 $C\xi$ 存在。

设 $w=e^{-x}\xi$，$P=-i\partial_x$。在此盒内
$$
       \|P w\|\le K\,(1+\|D\xi\|+\|k\xi\|),
$$
因为 $D=i(Y\partial_Y+1/2)-P$，且 $\xi\in\operatorname{Dom}k$ 由 $k^2\le4pH$。记 $\mathsf M$ 为物理质量。$w$ 在闭形式 $\mathfrak a$ 所对应的**算子域**中，作用为 $R\mathsf M^2\xi$，范数至多 $K\|H\xi\|$。确实 $\mathsf M^2\xi$ 存在且仍支在所取正半径紧段，由[质量的有限传播](../modular/pencil.md#闭包和紧支撑)及余弦的二阶差即得。在 $\mathfrak a$ 的紧支核心上，测试与 $w$ 的形式配对恰为对 $R\mathsf M^2\xi$ 的普通配对，闭包后即得结论。

将 $x$ 作 Fourier 变换。几乎处处固定 $p,Y,\tau$，用 $v=\widehat w(p,Y,\tau)$，则
$$
           v\in\operatorname{Dom} A_\tau,\qquad
           A_\tau=\tau^2+\tau B+C
$$
按形式和取相应的自伴算子。设 $v_>=(1-E_T)v$。由 $|B[z]|\le 2\|z\|\sqrt{C[z]}$ 的极化，有
$$
       |B(h,g)|\le\|h\|\sqrt{C[g]}+\|g\|\sqrt{C[h]} .
$$
例如先用 $-\varepsilon C-\varepsilon^{-1}\le B\le\varepsilon C+\varepsilon^{-1}$，在右端正形式的图范数中用 Cauchy，再对 $\varepsilon$ 优化。故
$$
     |B(v_>,v)|\le3\|v\|\sqrt{C[v_>]} ,
$$
因为 $\sqrt{C[v]}\le T\|v\|+\sqrt{C[v_>]}$ 且 $T\|v_>\|\le\sqrt{C[v_>]}$。由算子域在第一槽取 $v_>$，
$$
          C[v_>]=\Re\langle v_>,A_\tau v\rangle
                      -\tau^2\|v_>\|^2-\tau\Re B(v_>,v).
$$
于是
$$
             \sqrt{C[v_>]}\le T^{-1}\|A_\tau v\|+3|\tau|\|v\| .
$$
按 $p,Y,\tau$ 取 $L^2$ 范数。左端由 $C$ 的谱截断及 Plancherel 回到 $w$ 的高谱尾。再乘回 $e^x$，因 $\xi$ 的半径有上界，即得 (2)。

## 可复制的闭不等式

写 $\xi_< = E_T\xi,\ \xi_>=(1-E_T)\xi$，仅在重数因子上投影。由 $\xi=F\xi_<+F\xi_>$ 及 $F$ 的图界，
$$
  \sqrt{C[F\xi_<]}\le K T\|\xi\|,\quad
  \sqrt{C[F\xi_>]}\le K\sqrt{C[\xi_>]},\quad
  \|F\xi_>\|\le\frac K T\sqrt{C[\xi_>]} .
$$
这些不等式先在每个切片上使用。故由极化界，
$$
       |B[\xi]-B[F\xi_<]|\le K\|\xi\|\sqrt{C[\xi_>]}
$$
同样逐切片成立。由[一次项的真实读法 (3)](../copy/shape.md#在单份上和物理伸缩比较)，
$$
     a[\xi]=\langle \xi,D\xi\rangle-2\Im\langle H\xi,Q\xi\rangle
                         =\tfrac12\int B[\xi(p,Y,x)]\,dm .
$$
因此积分并代入 (2) 得
$$
         |a[\xi]|\le \tfrac12 b_F^{\rm sp}(T)+
           K\left(1+\frac{\|H\xi\|}T+\|D\xi\|+\|k\xi\|\right).
                                                                    \tag{3}
$$
这条闭条件同样适用于支在所选内紧盒的任意有限张量态，所有生成元均换成和。确实[保持传播范围的平滑](../copy/window.md#保持传播范围的平滑)已传递 $H,D,Q$ 的作用，还可加入 $k$。在固定 $p$ 带上 $kF_0(\epsilon\sqrt H)$ 作用有界，因为 $k^2\le4pH$，其中 $F_0$ 为该文的平滑核函数。以 $p$ 光滑截断和 $k$ 在 $|k|\le 2\sqrt{pH}$ 处取恒等的连续截断可把它写成允许的有界联合函数。在 $G_t$ 下 $k$ 同比伸缩，故平滑后的 $k$ 也可传递，撤去平滑时用 $H$ 图收敛即可。此处不直接复制 $E_T$。

## 让两项一阶矩同时为零

若 $B\ne0$，选 $w_0\in\mathcal D$ 使 $B[w_0]\ne0$，取实光滑紧支函数 $g(p,Y,x)$，$p$ 支撑避开零，归一
$$
                         \eta_0=g w_0 .
$$
按[开形状证明的末节](../copy/shape.md#回到形式域)，这份状态在 $H$ 的形式域和 $D$ 的算子域内，按速度形式读出 $a[\eta_0]\ne0$。它还满足
$$
                 \langle D\rangle_{\eta_0}
                         =\langle k\rangle_{\eta_0}=0 ,
$$
因为 $g$ 为实，两个生成元都是实微分算子乘 $i$。按同一末节取归一的算子域逼近 $\eta\to\eta_0$，在 $H$ 的形式图范数和 $D$ 的图范数内收敛，$p,Q$ 具有共同有界支撑且 $p$ 下端为正。于是 $k$ 图收敛，$a[\eta]\to a[\eta_0]$。下面先固定任一份逼近，未要求这些逼近有统一的 $\|H\eta\|$ 界。

取支在开盒内部更小紧盒的固定单位向量 $\omega\in\operatorname{Dom}H\cap\operatorname{Dom}D$。由[开形状的添加步骤](../copy/shape.md#同一盒中添上任意多份)，对固定充分小的 $\delta>0$，
$$
                   \zeta_n=\omega\otimes\eta_{\delta/n}^{\otimes n}
$$
支在同一内紧盒中。这里 $\eta_\lambda$ 用楔推进将各光面读数同乘 $\lambda$，$H$ 反向缩放，$k,D$ 不变。特别 $a[\zeta_n]=a[\omega]+n a[\eta]$ 且
$$
    \|H^{\rm sum}\zeta_n\|\le\|H\omega\|+n^2\|H\eta\|/\delta .
$$
对 $J=D,k$，张量独立性给出
$$
     \|J^{\rm sum}\zeta_n\|^2
         =\big(\langle J\rangle_\omega+n\langle J\rangle_\eta\big)^2
              +\operatorname{Var}_\omega J+n\operatorname{Var}_\eta J .
$$
在 (3) 中取 $n=\lfloor rT\rfloor$，先沿 (1) 的列令 $T\to\infty$ 并除以 $n$，再令 $r\downarrow0$。得到
$$
             |a[\eta]|\le K\big(
               |\langle D\rangle_\eta|+|\langle k\rangle_\eta|\big).
$$
常数不依赖逼近。最后令 $\eta\to\eta_0$ 即得矛盾。故 $B=0$，再由[有界一次项的共形判据](criterion.md#复制与有界性)得 (1)。
