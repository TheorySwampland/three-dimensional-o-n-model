# 第三轴的频率与完整低能谱锥

**研究推导，待复核。** 取[轴向低能谱锥](sharp.md)的同一自由格点模型。以下用**两条空间轴的欧氏模长**。设格步为一，$H$ 是原时间正转移的负对数，$P_x,P_y$ 是两根空间格轴的主支动量。对每个 $\eta>0$ 有 $b_\eta>0$，在全格反射 Hilbert 空间的联合谱上有
$$
  \boxed{\qquad E\le b_\eta\quad\Longrightarrow\quad
             \sqrt{p_x^2+p_y^2}\le (1+\eta) E .\qquad}               \tag{1}
$$
因此真实转移在任意有限物理能量带的极限中有完整相对论谱锥，不只在磁空间成立。不用标度协变、旋转协变的连续场或特殊压强界。

## 保留第三个动量

在原时间和 $x$ 的坐标平面取四组有向轴，旋转角为 $\alpha=0,\pi/2,\pi,3\pi/2$。第三空间轴 $y$ 保持不动。固定两个有界局部读数 $L_0,R_0$ 和 $k\ge0$。在[低能函数 (2)](tilt.md#低能函数)的每一组轴中另乘
$$
               Q_k=\mathbf 1_{\{|P_y|\ge k\}} .
$$
相同的正常界和[交域指数相合](tilt.md#交域估计)仍成立，指数率与 $k$ 无关。

确实，在共同实格点撤去能量截止后，随第三个坐标平移量 $j\in\mathbb Z$ 变化的数
$$
                      \mathbb E[L_0\,\tau_{q+je_y}R_0]
$$
在两种读法中完全相同。按第三轴平移的谱定理，这是两个有限复测度的同一列 Fourier 系数，故测度相等，乘指标 $Q_k$ 得同一读数。各侧恢复低能截止只付原先的指数误差。其余交域证明只用实格点相合和一致复上界，不需要 $Q_k$ 仍把向量限制在有界的第三坐标支撑中。相邻的两组轴相差 $\pi/2$，相应两管仍有包含实开集的凸交域，例如取实坐标沿两时间正轴之和，故同一证明适用。

## 复快度的任意大固定圆盘

固定 $A>1$ 和 $0<\epsilon<1/4$。取原轴非负半空间的有界局部函数 $F$，$L_0=\overline{\theta F}, R_0=F$，$\theta$ 为原时间反射。作一复变量代换
$$
          u=t+ix=e^\zeta,\qquad v=t-ix=e^{-\zeta},
         \qquad t=\cosh\zeta,\quad x=-i\sinh\zeta .
$$
令 $\zeta=a+i\vartheta$。在旋转 $\alpha$ 的轴上，$u'=e^{-i\alpha}u,\ v'=e^{i\alpha}v$，所以
$$
       \operatorname{Re}t'=\cosh a\,\cos(\vartheta-\alpha),\qquad
       \operatorname{Im}x'=-\sinh a\,\cos(\vartheta-\alpha).
$$
取任意大的**固定** $L>A+2$。由[轴向界](sharp.md#结论)，可选固定 $\sigma>0$ 充分小及相应原格截止 $b>0$，使四组轴都在自己的 $E\le b$ 上有 $|p_{x'}|,|p_y|\le(1+\sigma)E$，且
$$
                 (1+\sigma)\tanh(L+1)<1 .
$$
因此在 $|\zeta|\le L$ 内，凡 $\cos(\vartheta-\alpha)\ge1/2$ 都严格在这组的有界管内。四个这样的区域覆盖全盘。沿交叠使用前节估计，得到一个盘上全纯函数 $G_{N,k}$，模至多 $C_F$，在各选中的内部图上与相应低能函数相差 $O_F(e^{-\gamma N})$。特别在实快度轴和原点的小圆盘可始终取原轴，$\gamma>0$ 可以依赖 $L,b$，不依赖 $F,k$。

具体地，可在稍大的圆盘上用 $\cos(\vartheta-\alpha)>1/2$ 的光滑单位分解，对四个低能函数加权求和。因 $\max_\alpha\cos(\vartheta-\alpha)\ge 1/\sqrt 2$，分解的支撑能在上述开集中留出固定余量，并可在 $\vartheta$ 近零处只取原轴。加权和的 $\bar\partial$ 是分解导数乘相应函数差的和，故一致为 $O_F(e^{-\gamma N})$。取圆盘上的 Cauchy–Green 积分解去这项，因 $1/|\zeta-z|$ 在盘中一致可积，所减的校正也为同阶。这给出 $G_{N,k}$。整个步骤只须有限个紧交域，不要求含截止的格点谱函数本身满足旋转恒等式。

## 从零快度传递第三轴的代价

取 $r>0$ 充分小，仅依赖 $\epsilon$。把 $\sigma$ 也取小于 $\epsilon/16$。在 $|\zeta|\le r$ 中，原轴有
$$
 E\operatorname{Re}t+p_x\operatorname{Im}x
 \ \ge\ E(\cosh a-(1+\sigma)|\sinh a|)\cos\vartheta
 \ \ge\ (1-\epsilon/3)|p_y| .
$$
原轴可取[低能函数](tilt.md#低能函数)的 $j_0=0$。由此对 $0\le k\le k_0$，
$$
              \sup_{|\zeta|\le r}|G_{N,k}(\zeta)|
                        \le C_F e^{-(1-\epsilon/3)kN},
$$
其中 $k_0>0$ 选小于 $\gamma/2$。选参数的次序是先取 $r$，然后取 $L$ 充分大，之后才定 $\sigma,b,\gamma,k_0$。按三圆定理，在 $|\zeta|\le A$ 上，小圆界的权为
$$
                            \frac{\log(L/A)}{\log(L/r)} .
$$
取 $L$ 大到此权至少 $1-\epsilon/3$。回到实快度 $|a|\le A$ 的原轴谱函数，得到
$$
        \int_{E\le b,\ |p_y|\ge k}
           e^{-N(E\cosh a-p_x\sinh a)}\,d\nu_F
                     \le C'_F e^{-(1-\epsilon)kN} .                   \tag{2}
$$
此处 $\nu_F$ 是原轴上 $F$ 的正联合谱测度，真实快度时左侧正权没有相消。不能在选择 $L$ 之前固定低能截止。

令 $N\to\infty$，任取有理 $k\in(0,k_0)$，由正性和局部词稠密性，排除
$E\le b,\ |p_y|\ge k,\ E\cosh a-p_x\sinh a<(1-\epsilon)k$
的谱投影。只保留 $E\le\min(b,k_0/2)$，此时 $|p_y|\le k_0$，以有理 $k$ 逼近 $|p_y|$；$p_y=0$ 时直接使用所选 $\sigma$ 的轴向界。再取相反快度，得到
$$
    E\ \ge\ |p_x|\tanh a+
                   (1-\epsilon)|p_y|\operatorname{sech}a,
                       \qquad 0\le a\le A .                          \tag{3}
$$
只需先取有理快度再用连续性。向量 $(\tanh a,\operatorname{sech}a)$ 随 $a$ 从零到无穷扫过第一象限的单位圆弧，极限为 $(1,0)$。给定 $\eta>0$，先使 $\epsilon$ 充分小，再令 $A$ 固定而充分大，右侧上确界至少为 $\sqrt{p_x^2+p_y^2}/(1+\eta)$，遂证 (1)。

这项推导允许在全部有限物理能量激发上使用正能量管域。没有用它认定全空间上已经存在实现 Lorentz 变换的幺正表示。
