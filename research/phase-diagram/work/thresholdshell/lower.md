# 零场能量两点在格轴上的下界

研究推导，待复核。沿用[能量六次幂上界](specific.md)，三维最近邻铁磁球面，固定有限 $N\ge2$，$\beta$ 属于有序集内的紧区间 $J$。用两向平均
$$
      U_v(x)=s_x\cdot(s_{x+\mathbf e_v}+s_{x-\mathbf e_v})/2,\qquad
      U_c=\sum_{v=1}^3 c_v U_v,\qquad d_j(c)=\sum_v c_v d_{vj}
$$
和[方向系数](directional.md)。实系数 $c$ 可任意取，$|c|\le C$。令 $\nu$ 为零场沿 $T$ 选向态；能量矩也可用其共同转动平均。

## 结论

沿第一格轴有某个 $\sigma>0$，
$$
 \boxed{\quad
  r^6\operatorname{Cov}_\nu(U_c(0),U_c(r\mathbf e_1))
    \ge\frac{N-1}{32\pi^2\rho^2}
                    [4d_1(c)^2+d_2(c)^2+d_3(c)^2]-O(r^{-\sigma}) .
       \quad}                                                       \tag{1}
$$
适用于全部整数 $r\to\infty$。特别 $U=\sum_v U_v$ 满足
$$
 \boxed{\quad
   \liminf_r r^6\operatorname{Cov}_\nu(U(0),U(r\mathbf e_1))
                  \ge\frac{3(N-1)}{16\pi^2}
                                   |\partial_\beta\log\rho|^2 .
       \quad}                                                       \tag{2}
$$
若 $\partial_\beta\rho\ne0$，于是该能量相关的对数衰减指数恰为六。这里不主张归一化的系数有极限。

## 取比间距更大的场尺度

取 $R=r^{1+1/40}$，$h=R^{-2}$，以下每个 $O(r^{-\sigma})$ 可缩小 $\sigma>0$。先说明
$$
    r^6|\operatorname{Cov}_h(U_c(0),U_c(r\mathbf e_1))
               -\operatorname{Cov}_\nu(U_c(0),U_c(r\mathbf e_1))|
                                  = O(r^{-\sigma}).                 \tag{3}
$$
确实由[能量谱一次展开 (2)](specific.md#结论)及该页末段 $S'_0\in C^{0,1-\epsilon}$，谱差扣去常数后至多
$C_\epsilon(R^{-2}|q|^{1-\epsilon}+R^{-3+\epsilon})$，这里扣的是 $h S'_0(0)$。如该页在距离 $r$ 处作宽 $s=\lfloor r^{1-1/1000}\rfloor$ 的高阶反射平均，得
$$
        C_\epsilon r^6(R^{-2}s^{-4+\epsilon}
                               +R^{-3+\epsilon}s^{-3})+O(r^{-1})
$$
的上界，取 $\epsilon$ 充分小。居中键只需作固定次平移。

用平面 $x_1=r/2$ 的反射 $\Theta$。令 $\phi$ 为支在单位球内的平滑径向概率密度，$\delta=r^{-1/1000}$，$f_j=-\partial_j(\delta^{-3}\phi(\cdot/\delta))$，取 $N-1$ 根正交横轴 $Y^a$。在原点侧作
$$
                 Z_j^a=r^{1/2}\sum_x r^{-3} f_j(x/r)Y_x^a .
$$
记
$$
    W(u)=\frac1{4\pi |u|},\qquad
    B_{ij}=\left.\partial_{u_i}\partial_{v_j}
                W(u-\mathbf e_1-\mathcal R v)\right|_{u=v=0},
                   \quad\mathcal R=\operatorname{diag}(-1,1,1).
$$
直接求导有 $B=(4\pi)^{-1}\operatorname{diag}(2,1,1)$。以下有
$$
 \begin{aligned}
   \mu_h Z_i^a\Theta Z_j^b
       &=\mathbf1_{a=b}\,(m^2/\rho) B_{ij}+O(r^{-\sigma}),\\
   r^3\operatorname{Cov}_h(U_c(0),\Theta(Z_j^a)^2)
       &=-\lambda^2 d_j(c) B_{jj}^2+O(r^{-\sigma}),
                                     \qquad\lambda=m/\rho .
 \end{aligned}                                                      \tag{4}
$$

## 误差与核

第一行用[全频率横向谱 (1)](../thermal/inverse.md#结论)，以 $b=1/2$ 将真实谱换成 $m^2/(\rho |k|^2+mh)$。记 $s_0=r\delta$，格权 $r^{-3}f_j(x/r)$ 的 Fourier 乘子至多 $C_l\delta^{-1}(1+s_0|k|)^{-l}$，由离散分部。故替换费用至多 $C r\delta^{-2}s_0^{-3/2}$。给连续谱乘以原点邻域为一的光滑截断，去掉高频的代价在位置上任意幂小，见[双变量反演 (5)](absolute.md#双变量反演)。在缩放位置上把有质量的核换成 $W$，误差至多 $C\delta^{-2}r/R$。对所余光滑因子用 Riemann 和再积分分部，给 $B_{ij}$，误差 $O(\delta+r^{-1}\delta^{-3})$，其中 Riemann 误差用格权的绝对和 $O(\delta^{-1})$ 及一阶导数的积分 $O(\delta^{-2})$。

第二行直接用[全频率热响应 (1)](symbol.md#两条磁腿的全频率展开)。除回 $h^2$ 后余项在频率上一致为 $O_\epsilon(R^{1+\epsilon})$。乘两份权并加上总标度 $r^4$，代价至多
$C_\epsilon r^4 R^{1+\epsilon}\delta^{-2}s_0^{-6}$。
[位置式 (4)](absolute.md#双变量反演)中两个端点项用 $O_\epsilon(r^{-4+\epsilon})$ 与 $O(r^{-1})$，总计至多 $C_\epsilon r^{-1+\epsilon}\delta^{-2}$。质量项至多 $C(r/R)^2\delta^{-2}$。梯度项用该页 (5)，在离零处的缩放核一致收敛，去质量误差至多 $C\delta^{-2}r/R$。于是只剩两份梯度各与一枚导数窗的配对。按上段方式取回导数，所得为 $-\lambda^2\sum_i d_i(c) B_{ij}^2$。键平移一格只多 $O(r^{-1}\delta^{-2})$。这给 (4)。

对四枚 $Z$ 或其镜像，四次累积量为 $O(r^{-\sigma})$。按[四阶连通的锥管界](axes.md#去四阶连通项)，有界权的四枚和只付 $C R^9$，这里代价至多
$C R^9 r^{-10}\delta^{-16}$。上述各个误差在选定的 $R,\delta$ 下均为严格负幂。

## 同一镜面的投影

在正场用镜面反射内积，所有测试减去各自均值。反射可过点或过边，按[正转移](interior.md#用正转移去掉平均)均有半正定性。取 $r^3 U_c(0)$ 和全部 $(Z_j^a)^2$。后一组的 Gram 阵由 (4) 及四次连通界得到，对角元主项为
$2(m^2/\rho)^2 B_{jj}^2$，不同标号间为 $O(r^{-\sigma})$。故该阵一致可逆。对第一项作正交投影，用 (4) 第二行得
$$
     r^6 \operatorname{Cov}_h(U_c(0),U_c(r\mathbf e_1))
        \ge\frac{(N-1)\lambda^4}{2(m^2/\rho)^2}
                         \sum_j d_j(c)^2 B_{jj}^2-O(r^{-\sigma}).
$$
由 (3) 得 (1)。若 $c_v=1$，各 $d_j(c)=\partial_\beta\rho$，便得 (2)。

若有序分支有有限右端，(2) 左边开平方后的积分在该端必发散，由[刚度的退序判据](cusp.md#退序的必要符号)。其中强迫退序的负温导可用同页的纵向交矩识别。能量自相关本身不区分进入和退去两种方向。
