# 两条横向腿在一条实际格边处成直角

研究推导，待复核。三维最近邻铁磁球面，固定有限 $N\ge2$。沿用[单键局部能量](directional.md)，$\beta$ 在有序集内任意紧区间 $J$，$h=R^{-2}$ 沿纵轴，$D=\partial_\beta$。横轴 $Y$，单键 $E_v=s_0\cdot s_{\mathbf e_v}$，
$$
  K(x)=\mu_h(Y_0Y_x),\quad
  \lambda=m/\rho,\quad A=m^2/\rho,\quad
  W(u)=\frac{\exp(-\sqrt\lambda |u|)}{4\pi |u|}.
$$
把 $x,y$ 放在格点，$u=x/R,\ t=y/R$。以下 $u,t$ 在有界集且 $|u|,|t|,|u-t|$ 都离零。使用端点零而非键中点作参考至多改动下述余项。

## 三点主项

对每个 $\epsilon>0$，
$$
 \boxed{\quad
    R^4\operatorname{Cov}_h(E_v,Y_xY_y)
      =-\lambda^2\left[
           \frac{Dm}3 W(u)W(t)+
            \sum_{\alpha=1}^3 d_{v\alpha}
                      \partial_\alpha W(u)\partial_\alpha W(t)\right]
                              +O_\epsilon(R^{-1+\epsilon}).
       \quad}                                                       \tag{1}
$$
允许任意固定次 $D$。这里 $d_{v\alpha}$ 为[方向系数 (2)](directional.md#结论)。因此即使只看给定方向的一条边，除以 $K(y-x)$ 后也有 $R^{-3}$ 级主项。这将[有序桥中段的界](interior.md#结论)在宏观分离时提高了半幂，并把[不同内轴的抵消](axes.md)后剩余的系数写出。

取 $x=R\mathbf e_1,\ y=R\mathbf e_2$，$R$ 为正整数。对每个格边方向 $v$ 都有
$$
 \boxed{\qquad
       B_R(\beta)=\frac{3M}{h}\,
          \frac{\operatorname{Cov}_h(E_v,Y_xY_y)}{K(x)K(y)}
                 =-D\log m+O_\epsilon(R^{-1+\epsilon}).
       \qquad}                                                      \tag{2}
$$
事实上径向核的两份梯度没有共同的非零坐标，且由[实际横向二点](../thermal/endpoint.md#频率与空间)有 $K(x)=R^{-1}A W(u)+O_\epsilon(R^{-2+\epsilon})$，$M=m+O(R^{-1})$。也可把两腿沿不同格轴放在任意两个固定正比例的距离。

## 从波到点

按 $x,y$ 作双 Fourier 变换，记左侧未乘 $R^4$ 的协方差的变换为 $C_v(k,l)$，指数取正号。令 $p=R k,\ b=R l,\ T(p)=\lambda/(\lambda+|p|^2)$。在[两枚场微分 (1)](directional.md#结论)中两枚波都沿 $Y$，场导数正是 $h^2 C_v(k,l)$。变分解的一阶响应为 $T(p)Y$，二阶响应的纵分量由单位长度确定为 $-T(p)T(b)$。因此在 $|p|,|b|\le R^\delta$，
$$
 \begin{aligned}
       R^{-2}C_v(k,l)
         ={}&\frac{Dm}{3}[T(p)+T(b)-T(p)T(b)]\\
           &+\sum_\alpha d_{v\alpha}p_\alpha b_\alpha T(p)T(b)
                       +O_\epsilon(R^{-1+\epsilon}).
 \end{aligned}                                                      \tag{3}
$$
先将 $\delta$ 选得足够小，已把半格相位并入余项。每点量及其固定阶温导在所有频率上有统一多项式粗界，见[体量与插值规则](../thermal/motion.md#体量与插值规则)。

用[高阶平均](../thermal/endpoint.md#频率与空间)处理两份位置。这里不用假设横向端点连线沿格轴。三处中至少有两处各能找到一个坐标，使该处与其余两处在此坐标均相隔 $cR$。若有两处都做不到，取它们距离最大的坐标，第三处不可能在此坐标上同时靠近它们。一个位置即使落在另两层之间，也可在前后两个转移因子上各留 $c'R$ 步；由[坐标转移及切向谱锥](interior.md#用正转移去掉平均)，移动该位置时任一坐标 $j$ 阶差分为 $O_j(R^{-j})$。最后一处的移动用另外两处共同反移和[二项式差分](axes.md#三处平滑)即可。这些界对协方差的乘积项同样成立。

取宽 $s=\lfloor R^{1-\theta}\rfloor$，$0<\theta<\delta/2$。在 $x,y$ 的每个坐标上作 $I-(I-w*)^a$ 平滑，$w$ 为宽 $s$ 的光滑紧支概率，固定 $a$ 可任取大。去平滑总误差为 $O_a(R^{-a\theta})$。在稍大的有序紧区间用[温度差商的插值](../thermal/endpoint.md#频率与空间)，固定阶温导也能使误差小于任给负幂。对平滑后格点读数用 Fourier 反演，双变量换成 $p,b$ 后的系数正好为 (3)，左侧位置量乘 $R^4$。低频的替换误差至多 $C_\epsilon R^{-1+\epsilon}(R/s)^6$，其余格频率用乘子任意次衰减。预先缩小 $\epsilon,\theta$ 即可。

连续式中每个乘积可按两个变量分别反演，用两个光滑低频截断。平滑算子的各个平移后仍离原点有正距离，连续谱的高频尾按[单核反演](../thermal/endpoint.md#频率与空间)逐档分部积分，梯度项只多一次频率幂。$T(p)$、$T(b)$ 单独出现的项在另一位置给零点质量，分离处消失。余下两项分别为两枚 $\lambda W$ 的乘积及其梯度乘积，后一项有两枚虚数单位，故带负号。连续核在这里光滑，去平滑误差至多 $C_a(s/R)^a$，得到 (1)。

## 单键检验退序

由 (2)，在每个有序分支内的 $a<b$ 有
$$
       \lim_{R\to\infty}\int_a^b B_R(\beta)\,d\beta
                                     =\log\frac{m(a)}{m(b)} .        \tag{4}
$$
若该分支有有限右端，令 $b$ 从左趋于该端，上式右边趋于正无穷。只用[磁化连续性](../pressure/quarter.md)及端点处的零磁化，不要求磁化单调。还可保留 $y=-R\mathbf e_1$，取三种 $v$ 的和，再减去三种直角读数的和，各次均以 $K(x)K(y)$ 作分母。此时
$$
 \lim_{R\to\infty}
       \frac{\sum_v(B_R^{\rm opp}-B_R^{\rm right})}
                          {3(1+\sqrt\lambda)^2}
                         =\frac{D\rho}{m}.
$$
因此两种几何分别检测两份温导。对排除退序，(4) 只须在任一有限右端附近给出单边的积分上界。这里场强、两枚格点和测试中的键均可预先给定，不用读 $\rho$ 来选择。式 (1)–(3) 的余项常数可依赖于 $J$，尚无所需的一侧控制。
