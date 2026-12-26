# 由磁应力和整格正场识别全部整数荷与原键流

**条件定理，研究推导待复核。** 三维最近邻余弦 XY 在 $\beta_\chi$ 取整格自由态。假设

* 普通磁场有非零全格距弱极限，互离磁核共形。
* [面对角磁应力四点量](../../../ising-to-o-n/work/xy-cft/stress/diagonal.md#模板和四磁腿量) $B>0$。
* [整格中间正场压强检验 (2)](../current/screened.md)成立。使用磁盒和单位 $v_s$，场可随整数 $s$ 改变。

则[真整数荷与任意重叠流窗](../current/harmonic.md)和[圆球接触变换](../current/sphere.md)的全部结论在**全格距**成立。真实角流在所有互离核上就是[纯磁双腿规范流](../radial/template.md) $\mathcal J$，含任意多枚流及任意固定阶位置差商，全部互离正时间词不扩大纯磁反射空间。特别
$$
   \boxed{\quad
       \lim_{m\to\infty}-m^4 E j_i(0)j_i(m e_i)
                          =\frac1{16\pi^2 B_J}>0 ,\qquad
          j_i(x)=\beta_\chi\sin(\theta_{x+e_i}-\theta_x).
             \quad}                                                  \tag{1}
$$
不对 $i$ 求和。$B_J$ 是反对称磁对给出的四磁腿量。这里没有单盒预测、带内洞的压强或另给的流反射取等条件。三项原格前提尚未合取证明。

## 合成

[全格距的严格端点](../../../ising-to-o-n/work/xy-cft/endpoint/strict.md)给 $1/2<\Delta<3/4$。整格检验先给[标准柱曲率界](../../../ising-to-o-n/work/xy-cft/surface/warm.md)，继而由[完整盒上的截断](whole.md#原键流)及非零应力排除原键流的应力零能量部分。故每个共同聚点的实际流都是几何维二初级。以下步骤都在一个这样的聚点内进行。

1. [纯磁重数](cone.md)和[单流识别](single.md#先固定一次)给 $B_J>0$，且 $K=j-\mathcal J$ 在全部纯磁词前为零。球通量作用于一枚磁点时，$j$ 与 $\mathcal J$ 在联合空间内也取同一向量。
2. [通量平方在镜面锥上的作用](residue.md#球通量的平方)使 $K$ 本身能在镜面上作正插入。由[两次切向转动](rotation.md)得到 $K=0$。此处只用正交流的镜面正性，不依赖其与一枚磁腿的谱底分类。
3. 于是[一处法向反射取等](../radial/equality.md)在每个聚点均已满足，逐流替换给相同的全部普通磁流互离核。[真荷替换及固定互离核后的接触唯一性](contact.md)继而给出任意整数荷的全部响应，因而可以去掉选列。正时间反射空间的结论按[纯磁逼近及板估计](../current/harmonic.md#互离点的识别)取得。那里使用单盒预测的两处输入正是单流的反射取等和纯磁重数，这里由前两步供给。

具体地，在格距 $R^{-1}$ 取互离的极限位置 $x_{i,R}/R\to x_i$、任意固定整数荷 $b_i\ne0$，$u_k(R)^2=E z_0^k\bar z_{[R e_1]}^k$，以真空配分归一带源流测度。用逐键线积分的净流窗 $X_R$，有
$$
   \mathcal Z_{\mathbf b}(\mathbf x;A)=
    \lim_R \frac{[\sum_i b_i\delta_{x_{i,R}};\exp(iX_R(A))]}
                      {\prod_i u_{|b_i|}(R)} .
$$
极限在分离磁位置紧集及光滑窗的有限族复参数紧集上一致，含全部源导数，允许任意流窗重叠及压住荷点。对 Möbius 变换 $g$，写 $Dg=\lambda_g R_g$，则在两图支撑均紧且磁点有限时
$$
 \begin{aligned}
   \mathcal Z_{\mathbf b}(\mathbf x;g^*A)
      &=\prod_i\lambda_g(x_i)^{L_{|b_i|}}
                                   \mathcal Z_{\mathbf b}(g\mathbf x;A),\\
   \mathcal Z_{\mathbf b}(\mathbf x;A+d\xi)
      &=e^{-i\sum_i b_i\xi(x_i)}\mathcal Z_{\mathbf b}(\mathbf x;A).
 \end{aligned}
$$
球上有限正测度按[立体投影与截断](../current/sphere.md#圆球上的实净流测度)取得。上述接触总是扭转指数的导数，不把同键角流的普通乘积认作它。

## 可替代的第三项

若保留标准柱曲率界，另知**每个**共同聚点的原流为几何维二初级，例如用[一处伸缩通量等式 (3)](../radial/extension.md#质量轴和一份四点检验)，则无须另给正场检验。先由上面第一、二步得 (1)，两步均未用到高荷或正场。再由[法向二点余量为零的正场贯穿](../../../ising-to-o-n/work/xy-cft/smoothing/remainder.md#结论)得到固定磁剂量的中间正场检验，盒和单位与轴二点单位可比。于是第三步和所有真荷结论仍成立。这也说明在其余磁前提及柱界下，整格正场检验等价于每个聚点都没有应力零能量原流。
