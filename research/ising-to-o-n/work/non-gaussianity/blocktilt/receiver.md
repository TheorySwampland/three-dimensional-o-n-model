# 由宽纪录的报告预测到分离两点的软命中

**研究推导，待复核。** 沿用[两点取样](anchor.md)的模型、偶周期选态、W、宽二荷纪录及 $b_R/g_R\to c>0$。任意固定有限 $N\ge3$，用[全分量的薄层估计及整盒熵](../fock/layer.md#hermite-展开与熵)，代入[同协方差报告 (1)–(2)](../matched/channel.md)的证明。该证明的固定阶比较已对全部 $N$ 成立，其余只用整盒匹配熵一致有界及协方差算子范数一致有界。

## 分离的上界

取非负连续紧支窗 $w$、非负有界的有限长方体分片常值窗 $v$，两支撑有固定坐标面间隙。用[软命中](soft.md#结论)的
$$
  \nu=v\,dx,\qquad g_y(x)=G(y-x),\qquad
  H_\nu f(x)=\int G(x-z)f(z)\,d\nu(z),\qquad
  h_{t,\nu}(y)=t(g_y,(I+tH_\nu)^{-1}g_y)_\nu .
$$
对任意固定 $t>0$，在[分离两点测度](anchor.md#只在每圈有远对的地方取极限)上有
$$
   \boxed{\quad
    \int w(y)v(x)\frac{1-e^{-tc L(v)}}{L(v)}\,\Lambda(dL,dx,dy)
           \ \le\ \frac N2\,\alpha \int w(y)h_{t,\nu}(y)\,dy .
          \quad}                                                     \tag{1}
$$
商在零处取 $tc$。由位置边缘的绝对连续性，$\int v=0$ 时两边均为零，以下取 $\int v>0$。

## 用真面预测根

取覆盖两窗及附近区域的大盒，给出全部实轴的报告
$$
      O_i=\sqrt{\frac{t v(i/R)}{n g_R}}\,X_i+\xi_i,\qquad
      M_R(f)=\frac1{n\sqrt{g_R}}\sum_i f(i/R)X_i .
$$
$\xi$ 是独立标准高斯。取 $y_R/R\to y\in\operatorname{supp}w$，在根邻域和报告支撑之间取固定真面。记 $\Pi_0$ 为真面条件期望，取
$$
      m_R=\mathbb E[X_{y_R}/\sqrt{g_R}\mid O],\qquad
      m_R^0=\Pi_0(X_{y_R}/\sqrt{g_R}),\qquad
      D_R^0=b_R^{-1}\Pi_0(s_{y_R}s_{y_R}^\top-I/N).
$$
按[真面余张量 (1)](../frame/predict.md#结论)，在共同极限中
$$
       D^0=\tfrac\alpha2(m^0(m^0)^\top)_0+\Theta ,
       \qquad \mathbb E[\Theta\mid\mathcal M]=0 .
$$
$\mathcal M$ 含根侧各点及光滑磁窗的真面预测极限，括号下标零表示去迹。用报告侧各窗的镜像，$\mathcal M$ 同时含报告侧的真面预测。由[真面条件高斯 (2)](../positive/mirror.md#给定截至一张平面的真自旋)，实际报告侧的各磁窗减真面预测，联合极限是独立于 $(\mathcal M,\Theta)$ 的中心高斯族，该结论允许任意有界真面测试。报告的噪声另与全部自旋独立。因此可以在上述条件均值零中同时给定这些真实磁窗和噪声。这里只用余张量的一阶条件矩。

在每个联合极限中，
$$
 \begin{aligned}
     O(u)&=\sqrt{t}\, X(\sqrt v\,u)+\xi(u),\\
     m_R &\ \Longrightarrow\
        m=O\big(\sqrt{t v}\,(I+tH_\nu)^{-1}g_y\big),\\
     m&=\mathbb E[m^0\mid O],\qquad
                     \mathbb E[mm^\top]=h_{t,\nu}(y)\, I .
 \end{aligned}                                                      \tag{2}
$$
这里 $X$ 为连续高斯磁场，$\xi$ 为白噪声。说明几点取限细节。

* 以光滑概率密度 $\varphi_{\epsilon,y}$ 对应的 $M_R(\varphi_{\epsilon,y})$ 代替点读数。$\Pi_0$ 后的二阶差按镜像二点计算，跨正距的核连续，故先取格距极限、再送 $\epsilon\downarrow0$，误差趋零。给定真面两侧条件独立，因而再投到 $O$ 时同一估计仍成立。对固定 $\epsilon$，所用窗关于 $U_i=X_i/\sqrt{n g_R}$ 的系数二范数有界，故由[整盒预测 (2)](../matched/channel.md#额外的磁读数)，可在二阶范数下改用匹配高斯的线性回归。
* 用该文末段的算子范数收敛。两侧乘有界分片常值窗的格点近似后同样成立，远处用有界收敛，近处用行列积分估计即可。故线性预报系数在 $L^2$ 收敛。再送 $\epsilon\downarrow0$，点端在报告区的协方差列趋于 $g_y$，给出 (2) 中的系数。
* 格点报告的固定线性测试，在格胞常值等距嵌入下分为磁窗和独立噪声。由算子范数界可用固定光滑窗二次逼近，故这一步可以与 $(m_R^0,D_R^0)$ 同时取限。$(m^0,O)$ 联合高斯，颜色协方差是标量。在报告支撑上，$m^0$ 与真实磁窗的协方差就是对 $g_y$ 的积分，因有真面条件独立。高斯回归即得 (2) 末行。

于是 $\mathbb E[\Theta\mid m]=0$，并且 $m^0-m$ 与 $m$ 独立，协方差为标量。因 $h_{t,\nu}(y)>0$，可置 $e=m/|m|$，用 $e_R=m_R/|m_R|$，在零处任取可测单位方向。由真面二阶矩界和 (2)，
$$
   \frac{N}{N-1}\mathbb E[e_R^\top D_R^0 e_R]
      \longrightarrow
   \frac{N}{N-1}\frac{\alpha}2
          \mathbb E\!\left[(1-1/N)|m|^2\right]
      =\frac N2\alpha h_{t,\nu}(y).                                  \tag{3}
$$

## 根时间

对[有限图根估计 (2)](soft.md#报告和根处的方向)，右边使用报告预测的张量。由于 $e_R$ 是报告的函数，在期望中可改用真面预测 $D_R^0$，恰得 (3)。可在固定 $R$ 先取热力学极限。具体说，报告支在固定有限格点集，噪声卷积后后验有界读数在每个报告值收敛。$R$ 充分大时 $v$ 至少一格为正，后验磁预测是非恒零的实解析函数，因它与该格报告有正协方差。零集 Lebesgue 测度为零。高斯噪声及固定 $R$ 的有界信号给出尾部截断，故右边可先传到所取周期态。根随格距在紧集内移动时 (3) 成立，故乘 $w(y_R/R)/n$ 求和得到 (1) 的右边。

同一求和后左边在有限图恰为
$$
  \int w(y)v(x)\frac{1-\exp[-t(b_R/g_R)L(v)]}{L(v)}
                                   \,\Lambda_R(dL,dx,dy).
$$
商一致有界且在 $L(v)=0$ 连续。由[加标记恒等式](anchor.md#只在每圈有远对的地方取极限)，分离两点测度下 $L$ 几乎处处不赋质量于 $v$ 的分片边界，故可直接取极限。这证明 (1)。
